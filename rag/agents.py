"""The two-agent pipeline.

  Agent 1 (planner)  event text        -> search plan (queries, doc filter)
  Elasticsearch      search plan       -> fused hybrid hits
  Agent 2 (verdict)  hits + event      -> grounded, cited answer

Splitting it this way matters: the planner turns a referee's plain-language
description into rulebook vocabulary, which is exactly where a single-shot RAG
call loses recall. The verdict agent then never sees the raw corpus -- only the
retrieved passages -- so it cannot invent an article that does not exist.
"""

import logging
import time

from django.conf import settings

from . import llm, retrieval
from .prompts import PLANNER_SYSTEM, PLANNER_USER, VERDICT_SYSTEM, VERDICT_USER

log = logging.getLogger(__name__)

VALID_DOC_TYPES = {"kurallar", "disiplin", "yorum"}


def _context_block(context):
    if not context:
        return ""
    lines = [f"- {k}: {v}" for k, v in context.items() if v]
    return "\nEK BAĞLAM:\n" + "\n".join(lines) + "\n" if lines else ""


# ------------------------------------------------------------------- agent 1
def plan(event_text, context=None):
    messages = [
        {"role": "system", "content": PLANNER_SYSTEM},
        {"role": "user", "content": PLANNER_USER.format(event=event_text, context_block=_context_block(context))},
    ]
    try:
        data = llm.chat_json(messages, model=settings.LLM.get("planner_model"), max_tokens=600)
    except llm.LLMError as exc:
        log.warning("Planner failed (%s); falling back to raw-text search.", exc)
        data = {}

    queries = [q for q in (data.get("queries") or []) if isinstance(q, str) and q.strip()]
    key_terms = [t for t in (data.get("key_terms") or []) if isinstance(t, str)]

    # Always keep the raw text as a query. The planner can drift; BM25 on the
    # user's own words is a cheap safety net.
    if event_text not in queries:
        queries.append(event_text)
    if key_terms:
        queries.append(" ".join(key_terms))

    docs = [d for d in (data.get("target_docs") or []) if d in VALID_DOC_TYPES]

    return {
        "normalized_event": data.get("normalized_event") or event_text,
        "actors": data.get("actors") or [],
        "key_terms": key_terms,
        "target_docs": docs,  # empty list == search both documents
        "queries": queries[:5],
        "degraded": not bool(data.get("queries")),
    }


# ------------------------------------------------------------------- agent 2
DOC_TYPE_LABELS = {
    "kurallar": "Oyun Kuralları",
    "disiplin": "Disiplin Yönetmeliği",
    "yorum": "Resmi Yorum / Örnek Olay (OBRI)",
}


def _format_passages(hits):
    out = []
    for i, h in enumerate(hits, 1):
        label = DOC_TYPE_LABELS.get(h.get("doc_type"), h.get("doc_type") or "?")
        madde = h.get("article_no") or "?"
        head = f" - {h['heading']}" if h.get("heading") else ""
        out.append(f"[{i}] ({label} / Madde {madde}{head})\n{h['text']}")
    return "\n\n".join(out) if out else "(Belgelerde eşleşen madde bulunamadı.)"


def verdict(event_text, plan_data, hits, context=None):
    messages = [
        {"role": "system", "content": VERDICT_SYSTEM},
        {
            "role": "user",
            "content": VERDICT_USER.format(
                event=event_text,
                context_block=_context_block(context),
                plan=plan_data.get("normalized_event", ""),
                passages=_format_passages(hits),
            ),
        },
    ]
    try:
        # Multi-issue events (several fouls/violations at once) need a longer
        # schema (coklu_durum_analizi / uygulama_sirasi / oyunun_yeniden_baslamasi),
        # and the small models this project targets are verbose in Turkish --
        # a tight budget here just means the JSON gets cut off mid-object.
        # Kept well under free-tier TPM ceilings (e.g. Groq's 8000 tok/min on
        # `on_demand`): see RETRIEVAL_TOP_K and LLM_REASONING_EFFORT in .env.
        data = llm.chat_json(messages, max_tokens=3600)
    except llm.LLMError as exc:
        log.warning("Verdict agent failed: %s", exc)
        return {
            "ozet": "",
            "sonuc": "",
            "hata": str(exc),
            "yetersiz_dayanak": True,
            "guven": "dusuk",
            "dayanak_maddeler": [],
            "coklu_durum_analizi": [],
            "uygulama_sirasi": [],
            "oyunun_yeniden_baslamasi": {},
            "nihai_karar": {
                "durum": "belirsiz",
                "yapilan_islem": "",
                "gerekce": f"Model hatası nedeniyle değerlendirme yapılamadı: {exc}",
                "dogrusu": "",
            },
        }
    data.setdefault("dayanak_maddeler", [])
    data.setdefault("guven", "orta")
    data.setdefault("yetersiz_dayanak", not hits)
    data.setdefault("coklu_durum_analizi", [])
    data.setdefault("uygulama_sirasi", [])
    if not isinstance(data.get("oyunun_yeniden_baslamasi"), dict):
        data["oyunun_yeniden_baslamasi"] = {}

    nihai = data.get("nihai_karar") or {}
    if not isinstance(nihai, dict):
        nihai = {}
    nihai.setdefault("durum", "belirsiz")
    nihai.setdefault("yapilan_islem", "")
    nihai.setdefault("gerekce", "")
    nihai.setdefault("dogrusu", "")
    if data["yetersiz_dayanak"] and nihai["durum"] in ("dogru", "yanlis", "kismen_dogru"):
        nihai["durum"] = "belirsiz"
    data["nihai_karar"] = nihai
    return data


# ------------------------------------------------------------------ pipeline
def analyze(event_text, context=None, top_k=None):
    started = time.perf_counter()

    plan_data = plan(event_text, context)
    hits = retrieval.search(plan_data["queries"], plan_data["target_docs"], top_k)
    verdict_data = verdict(event_text, plan_data, hits, context)

    return {
        "event": event_text,
        "context": context or {},
        "plan": plan_data,
        "hits": hits,
        "verdict": verdict_data,
        "llm": llm.describe(),
        "took_ms": int((time.perf_counter() - started) * 1000),
    }
