"""Pluggable LLM backend.

The whole point of this module: nothing above it knows or cares where the model
runs. Swap a single env var to move between
  - a local Ollama daemon (dev, free),
  - any OpenAI-compatible /chat/completions endpoint -- Groq, OpenRouter, or
    your own llama.cpp / vLLM server deployed on Railway (also free of API cost,
    just not free of Railway compute cost),
  - a stub that returns canned output so the Django UI is workable with no model
    installed at all.
"""

import json
import logging
import re
import time

import requests
from django.conf import settings

log = logging.getLogger(__name__)

TIMEOUT = 180  # CPU-hosted 7B models are slow; do not make this small


class LLMError(RuntimeError):
    pass


# ------------------------------------------------------------------ backends
def _ollama_chat(messages, model, json_mode, temperature, max_tokens):
    cfg = settings.LLM
    payload = {
        "model": model or cfg["ollama_model"],
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature, "num_predict": max_tokens},
    }
    if json_mode:
        payload["format"] = "json"
    r = requests.post(f"{cfg['ollama_host']}/api/chat", json=payload, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["message"]["content"]


def _openai_chat(messages, model, json_mode, temperature, max_tokens):
    cfg = settings.LLM
    base = (cfg["base_url"] or "").rstrip("/")
    if not base:
        raise LLMError("LLM_BASE_URL is not set for the 'openai' backend.")
    payload = {
        "model": model or cfg["model"] or "local-model",
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
    if cfg.get("reasoning_effort"):
        payload["reasoning_effort"] = cfg["reasoning_effort"]
    headers = {"Content-Type": "application/json"}
    if cfg["api_key"]:
        headers["Authorization"] = f"Bearer {cfg['api_key']}"
    r = requests.post(f"{base}/chat/completions", json=payload, headers=headers, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


def _stub_chat(messages, model, json_mode, temperature, max_tokens):
    user = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "")
    if json_mode:
        # Empty plan on purpose: agents.plan() then falls back to searching the
        # user's raw text, and flags the result as degraded. Echoing the prompt
        # template back as a "query" would only poison BM25.
        return json.dumps({"queries": [], "target_docs": [], "_stub": True}, ensure_ascii=False)
    return (
        "[STUB YANIT] Dil modeli yapılandırılmamış. Aşağıdaki maddeler arama "
        "motoru tarafından bulundu; yorum için LLM_BACKEND ayarlayın."
    )


BACKENDS = {"ollama": _ollama_chat, "openai": _openai_chat, "stub": _stub_chat}


# -------------------------------------------------------------------- public
_alive_cache = {"checked_at": 0.0, "alive": False}
ALIVE_TTL = 30  # seconds


def _ollama_alive():
    """Cached liveness probe -- active_backend() runs several times per request
    and an unreachable daemon should not cost a round trip each time."""
    now = time.monotonic()
    if now - _alive_cache["checked_at"] < ALIVE_TTL:
        return _alive_cache["alive"]
    try:
        requests.get(f"{settings.LLM['ollama_host']}/api/tags", timeout=2).raise_for_status()
        alive = True
    except Exception:
        alive = False
    _alive_cache.update(checked_at=now, alive=alive)
    return alive


def active_backend():
    """Resolve 'auto' to something concrete, so the UI can show what ran."""
    name = (settings.LLM["backend"] or "auto").lower()
    if name != "auto":
        return name
    if settings.LLM["base_url"]:
        return "openai"
    if _ollama_alive():
        return "ollama"
    return "stub"


def describe():
    backend = active_backend()
    cfg = settings.LLM
    model = {
        "ollama": cfg["ollama_model"],
        "openai": cfg["model"] or "(LLM_MODEL unset)",
        "stub": "-",
    }.get(backend, "-")
    return {"backend": backend, "model": model, "is_stub": backend == "stub"}


RATE_LIMIT_RETRIES = 2  # free-tier TPM caps (e.g. Groq's 8000 tok/min) are easy
RATE_LIMIT_BACKOFF = [5, 15]  # to hit back-to-back; a short retry smooths that over


def chat(messages, *, model=None, json_mode=False, temperature=0.1, max_tokens=1200):
    backend = active_backend()
    fn = BACKENDS.get(backend)
    if fn is None:
        raise LLMError(f"Unknown LLM_BACKEND: {backend}")
    attempt = 0
    while True:
        try:
            return fn(messages, model, json_mode, temperature, max_tokens)
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status == 429 and attempt < RATE_LIMIT_RETRIES:
                time.sleep(RATE_LIMIT_BACKOFF[attempt])
                attempt += 1
                continue
            raise LLMError(f"{backend} backend unreachable: {exc}") from exc
        except requests.RequestException as exc:
            raise LLMError(f"{backend} backend unreachable: {exc}") from exc
        except (KeyError, ValueError) as exc:
            raise LLMError(f"{backend} returned an unexpected response: {exc}") from exc


def chat_json(messages, **kwargs):
    """Ask for JSON and parse defensively -- small local models love to wrap
    JSON in prose or a ```json fence."""
    raw = chat(messages, json_mode=True, **kwargs)
    return parse_json(raw)


def parse_json(raw):
    if not raw:
        raise LLMError("Empty model response")
    text = raw.strip()
    fence = re.search(r"```(?:json)?\s*(.+?)```", text, re.S)
    if fence:
        text = fence.group(1).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        try:
            return json.loads(text[start : end + 1])
        except json.JSONDecodeError:
            pass
    raise LLMError(f"Model did not return valid JSON: {raw[:300]}")
