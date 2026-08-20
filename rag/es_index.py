"""Elasticsearch client + index definition.

One index holds both the BM25 side (Turkish-analyzed text) and the vector side
(dense_vector with HNSW). Hybrid fusion happens in Python (see retrieval.py)
because Elasticsearch's built-in `rrf` retriever is a licensed feature -- doing
it ourselves keeps this running on the free basic license.
"""

import time

from django.conf import settings
from elasticsearch import Elasticsearch

_client = None


def client():
    global _client
    if _client is None:
        cfg = settings.ES
        # Without these, a dead ES node sends elasticsearch-py into an
        # exponential-backoff retry storm: a single page load stacks ~10
        # searches x 30s of retries and appears to hang. Fail fast instead --
        # retrieval.py already degrades gracefully on an empty result.
        kwargs = {
            "request_timeout": 20,
            "max_retries": 0,
            "retry_on_timeout": False,
        }
        if cfg.get("username"):
            kwargs["basic_auth"] = (cfg["username"], cfg["password"] or "")
        _client = Elasticsearch(cfg["url"], **kwargs)
    return _client


def index_name():
    return settings.ES["index"]


def index_body():
    return {
        "settings": {
            "number_of_shards": 1,
            "number_of_replicas": 0,
            "analysis": {
                "filter": {
                    "tr_stop": {"type": "stop", "stopwords": "_turkish_"},
                    "tr_stemmer": {"type": "stemmer", "language": "turkish"},
                    "tr_lowercase": {"type": "lowercase", "language": "turkish"},
                },
                "analyzer": {
                    # Stemmed: matches "faul" <-> "faulü", "ihraç" <-> "ihracı".
                    "tr_text": {
                        "tokenizer": "standard",
                        "filter": ["apostrophe", "tr_lowercase", "tr_stop", "tr_stemmer", "asciifolding"],
                    },
                    # Unstemmed: keeps exact terms the stemmer would mangle
                    # (article numbers, "teknik faul", proper nouns).
                    "tr_plain": {
                        "tokenizer": "standard",
                        "filter": ["apostrophe", "tr_lowercase", "asciifolding"],
                    },
                },
            },
        },
        "mappings": {
            "properties": {
                "chunk_id": {"type": "keyword"},
                "doc_slug": {"type": "keyword"},
                "doc_type": {"type": "keyword"},
                "doc_title": {"type": "keyword"},
                "article_no": {"type": "keyword"},
                "heading": {
                    "type": "text",
                    "analyzer": "tr_text",
                    "fields": {"plain": {"type": "text", "analyzer": "tr_plain"}},
                },
                "text": {
                    "type": "text",
                    "analyzer": "tr_text",
                    "fields": {"plain": {"type": "text", "analyzer": "tr_plain"}},
                },
                "page": {"type": "integer"},
                "position": {"type": "integer"},
                "embedding": {
                    "type": "dense_vector",
                    "dims": settings.EMBED["dims"],
                    "index": True,
                    "similarity": "cosine",
                },
            }
        },
    }


def create_index(recreate=False):
    es = client()
    name = index_name()
    exists = es.indices.exists(index=name)
    if exists and recreate:
        es.indices.delete(index=name)
        exists = False
    if not exists:
        es.indices.create(index=name, **index_body())
        return "created"
    return "exists"


_ping_cache = {"checked_at": 0.0, "alive": False}
PING_TTL = 5  # short, so the UI notices ES coming up without a restart


def ping(timeout=2, use_cache=True):
    """Cheap liveness check with its own short timeout, so callers can bail out
    before paying full search timeouts. Result is cached briefly because the
    status panel and every retrieval call both ask."""
    now = time.monotonic()
    if use_cache and now - _ping_cache["checked_at"] < PING_TTL:
        return _ping_cache["alive"]
    try:
        alive = bool(client().options(request_timeout=timeout).ping())
    except Exception:
        alive = False
    _ping_cache.update(checked_at=now, alive=alive)
    return alive
