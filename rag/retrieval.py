"""Hybrid retrieval: BM25 + kNN, fused with Reciprocal Rank Fusion in Python.

Why both:
  - BM25 nails exact rulebook vocabulary and article numbers ("teknik faul",
    "Madde 33") but misses a referee describing the same thing in plain words.
  - Vectors catch the paraphrase ("oyuncu hakeme bagirdi") but are weak on exact
    identifiers.
RRF merges the two ranked lists without needing the scores to be comparable,
which they are not.
"""

import logging

from django.conf import settings

from . import es_index
from .embeddings import embed_query

log = logging.getLogger(__name__)

RRF_K = 60
SOURCE_FIELDS = ["chunk_id", "doc_slug", "doc_type", "doc_title", "article_no", "heading", "text", "page"]


def _bm25_query(query_text, doc_types=None, size=50):
    must = {
        "multi_match": {
            "query": query_text,
            "type": "best_fields",
            "fields": ["heading^3", "heading.plain^3", "text^1.5", "text.plain", "article_no^2"],
            "tie_breaker": 0.3,
        }
    }
    body = {"query": {"bool": {"must": [must]}}}
    if doc_types:
        body["query"]["bool"]["filter"] = [{"terms": {"doc_type": list(doc_types)}}]
    return dict(
        body,
        size=size,
        _source=SOURCE_FIELDS,
        highlight={"fields": {"text": {"fragment_size": 220, "number_of_fragments": 2}}},
    )


def _knn_query(vector, doc_types=None, size=50):
    # OpenSearch's kNN plugin nests the vector query under `query.knn.<field>`
    # (unlike Elasticsearch 8's top-level `knn` search parameter). There's no
    # direct `num_candidates` oversampling knob here -- ef_search covers that
    # role, and the index's small size (a few hundred chunks) makes the
    # default plenty accurate.
    knn_clause = {"vector": vector, "k": size}
    if doc_types:
        knn_clause["filter"] = {"terms": {"doc_type": list(doc_types)}}
    return {"query": {"knn": {"embedding": knn_clause}}, "size": size, "_source": SOURCE_FIELDS}


def _run(body):
    try:
        res = es_index.client().search(index=es_index.index_name(), body=body)
        return res["hits"]["hits"]
    except Exception as exc:  # index missing, cluster down, mapping mismatch
        log.warning("Search failed: %s", exc)
        return []


def rrf_fuse(ranked_lists, k=RRF_K):
    """ranked_lists: list of lists of ES hits, each already in rank order."""
    scores, payload = {}, {}
    for lst in ranked_lists:
        for rank, hit in enumerate(lst, start=1):
            cid = hit["_source"]["chunk_id"]
            scores[cid] = scores.get(cid, 0.0) + 1.0 / (k + rank)
            if cid not in payload:
                payload[cid] = hit
            elif hit.get("highlight") and not payload[cid].get("highlight"):
                payload[cid]["highlight"] = hit["highlight"]
    return sorted(
        ({"score": s, "hit": payload[cid]} for cid, s in scores.items()),
        key=lambda x: x["score"],
        reverse=True,
    )


def search(queries, doc_types=None, top_k=None):
    """Run every planner-suggested query through both channels and fuse.

    queries: list of query strings (Agent 1 usually produces 2-4).
    """
    if isinstance(queries, str):
        queries = [queries]
    queries = [q for q in queries if q and q.strip()]
    if not queries:
        return []

    # One liveness check up front. Otherwise every query x every channel pays
    # its own connection timeout and the request appears to hang.
    if not es_index.ping():
        log.warning("Search cluster unreachable at %s; returning no hits.", settings.ES["url"])
        return []

    cfg = settings.RETRIEVAL
    top_k = top_k or cfg["top_k"]

    ranked_lists = []
    bm25_ranks, vec_ranks = {}, {}

    for q in queries:
        bm25_hits = _run(_bm25_query(q, doc_types, cfg["bm25_candidates"]))
        ranked_lists.append(bm25_hits)
        for r, h in enumerate(bm25_hits, 1):
            cid = h["_source"]["chunk_id"]
            bm25_ranks[cid] = min(bm25_ranks.get(cid, 10**6), r)

        try:
            vec = embed_query(q)
        except Exception as exc:
            log.warning("Embedding failed, running keyword-only: %s", exc)
            continue
        knn_hits = _run(_knn_query(vec, doc_types, cfg["knn_candidates"]))
        ranked_lists.append(knn_hits)
        for r, h in enumerate(knn_hits, 1):
            cid = h["_source"]["chunk_id"]
            vec_ranks[cid] = min(vec_ranks.get(cid, 10**6), r)

    fused = rrf_fuse(ranked_lists)[:top_k]

    results = []
    for item in fused:
        src = item["hit"]["_source"]
        cid = src["chunk_id"]
        results.append(
            {
                **src,
                "rrf_score": round(item["score"], 5),
                "bm25_rank": bm25_ranks.get(cid),
                "vector_rank": vec_ranks.get(cid),
                "highlight": (item["hit"].get("highlight", {}).get("text") or []),
                "matched_by": _matched_by(bm25_ranks.get(cid), vec_ranks.get(cid)),
            }
        )
    return results


def _matched_by(bm25, vec):
    if bm25 and vec:
        return "her ikisi"
    if bm25:
        return "anahtar kelime"
    if vec:
        return "anlamsal"
    return "-"
