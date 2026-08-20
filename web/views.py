import logging

from django.conf import settings
from django.shortcuts import get_object_or_404, render

from rag import agents, es_index, llm
from rag.models import Document, Query

from .forms import EventForm

log = logging.getLogger(__name__)


def _system_status():
    """Everything the operator needs to know at a glance: is the search engine
    up, is anything indexed, and which model is actually answering."""
    es_up = es_index.ping()
    counts, total = {}, 0
    if es_up:
        try:
            es = es_index.client()
            if es.indices.exists(index=es_index.index_name()):
                res = es.search(
                    index=es_index.index_name(),
                    size=0,
                    aggs={"by_type": {"terms": {"field": "doc_type"}}},
                )
                total = res["hits"]["total"]["value"]
                counts = {b["key"]: b["doc_count"] for b in res["aggregations"]["by_type"]["buckets"]}
        except Exception as exc:
            log.warning("ES status check failed: %s", exc)

    return {
        "es_up": es_up,
        "es_url": settings.ES["url"],
        "es_index": settings.ES["index"],
        "chunk_total": total,
        "chunk_counts": counts,
        "has_kurallar": counts.get("kurallar", 0) > 0,
        "has_disiplin": counts.get("disiplin", 0) > 0,
        "llm": llm.describe(),
        "embed_model": settings.EMBED["model"],
        "documents": Document.objects.all(),
    }


def index(request):
    status = _system_status()
    result = None
    form = EventForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        event = form.cleaned_data["event"].strip()
        result = agents.analyze(event, form.context_data(), top_k=form.cleaned_data.get("top_k"))
        Query.objects.create(
            event_text=event,
            plan=result["plan"],
            hits=result["hits"],
            verdict=result["verdict"],
            llm_backend=f"{result['llm']['backend']}:{result['llm']['model']}",
            took_ms=result["took_ms"],
        )

    return render(request, "web/index.html", {"form": form, "result": result, "status": status})


def status(request):
    return render(request, "web/status.html", {"status": _system_status()})


def history(request):
    return render(request, "web/history.html", {"queries": Query.objects.all()[:50]})


def history_detail(request, pk):
    q = get_object_or_404(Query, pk=pk)
    result = {
        "event": q.event_text,
        "plan": q.plan or {},
        "hits": q.hits or [],
        "verdict": q.verdict or {},
        "llm": {"backend": q.llm_backend, "model": "", "is_stub": False},
        "took_ms": q.took_ms,
    }
    return render(request, "web/index.html", {"form": EventForm(), "result": result, "status": _system_status()})
