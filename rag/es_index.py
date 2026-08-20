"""OpenSearch client + index definition.

One index holds both the BM25 side (Turkish-analyzed text) and the vector side
(knn_vector with HNSW). Hybrid fusion happens in Python (see retrieval.py)
so it works the same whether the cluster is a licensed Elasticsearch feature
or not -- and because we target OpenSearch specifically: the free hosted tier
this project runs on (Bonsai's sandbox) serves OpenSearch, and the official
elasticsearch-py v8 client refuses to talk to a non-Elastic-branded server
(UnsupportedProductError). OpenSearch's query DSL is close enough to ES 7.x
that BM25 queries are unchanged; only the kNN query shape differs.
"""

import time

from django.conf import settings
from opensearchpy import OpenSearch

_client = None


def client():
    global _client
    if _client is None:
        cfg = settings.ES
        # Without these, a dead node sends the client into an exponential-
        # backoff retry storm: a single page load stacks ~10 searches x 30s
        # of retries and appears to hang. Fail fast instead -- retrieval.py
        # already degrades gracefully on an empty result.
        kwargs = {
            "timeout": 20,
            "max_retries": 0,
            "retry_on_timeout": False,
        }
        if cfg.get("username"):
            kwargs["http_auth"] = (cfg["username"], cfg["password"] or "")
        _client = OpenSearch(hosts=[cfg["url"]], **kwargs)
    return _client


def index_name():
    return settings.ES["index"]


def index_body():
    return {
        "settings": {
            "index": {"knn": True},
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
                    "type": "knn_vector",
                    "dimension": settings.EMBED["dims"],
                    "method": {
                        "name": "hnsw",
                        "space_type": "cosinesimil",
                        # Pure-Lucene engine: no extra native library, and it's
                        # the one that supports efficient filtered kNN (used to
                        # scope a search to doc_type) on OpenSearch 2.4+.
                        "engine": "lucene",
                        "parameters": {"ef_construction": 128, "m": 16},
                    },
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
        es.indices.create(index=name, body=index_body())
        return "created"
    return "exists"


_ping_cache = {"checked_at": 0.0, "alive": False}
PING_TTL = 5  # short, so the UI notices the cluster coming up without a restart


def ping(timeout=2, use_cache=True):
    """Cheap liveness check with its own short timeout, so callers can bail out
    before paying full search timeouts. Result is cached briefly because the
    status panel and every retrieval call both ask."""
    now = time.monotonic()
    if use_cache and now - _ping_cache["checked_at"] < PING_TTL:
        return _ping_cache["alive"]
    try:
        alive = bool(client().ping(request_timeout=timeout))
    except Exception:
        alive = False
    _ping_cache.update(checked_at=now, alive=alive)
    return alive
