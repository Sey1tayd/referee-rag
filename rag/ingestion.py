"""Shared embed + bulk-index logic used by every ingestion command.

Kept separate from chunking.py (which turns raw text into chunks) so that
structured sources (JSON) can build chunk dicts directly, without going
through the article-regex heuristic, and still share the same indexing path.
"""

from django.conf import settings
from django.core.management.base import CommandError
from opensearchpy.helpers import bulk

from . import es_index
from .embeddings import embed_passages
from .models import Document


def index_chunks(chunks, *, slug, title, doc_type, source_path="", batch=32, stdout=None):
    """Embed and bulk-index a list of chunk dicts, replacing any prior chunks
    for this slug. Returns the number of chunks successfully indexed."""

    def say(msg):
        if stdout:
            stdout.write(msg)

    if not chunks:
        raise CommandError("Hicbir parca uretilemedi.")

    if not es_index.ping():
        raise CommandError("Arama kumesine ulasilamadi. `docker compose up -d opensearch`")
    es_index.create_index()

    es = es_index.client()
    # Re-ingesting the same document must not leave stale chunks behind.
    es.delete_by_query(
        index=es_index.index_name(),
        body={"query": {"term": {"doc_slug": slug}}},
        refresh=True,
        conflicts="proceed",
    )

    say("Embedding uretiliyor (ilk calistirmada model indirilir)...")
    actions = []
    for i in range(0, len(chunks), batch):
        group = chunks[i : i + batch]
        vectors = embed_passages([c["text"] for c in group])

        # A dims mismatch between EMBED_MODEL and EMBED_DIMS only surfaces as
        # a cryptic ES mapping error, so catch it on the first batch.
        if i == 0 and len(vectors[0]) != settings.EMBED["dims"]:
            raise CommandError(
                f"EMBED_DIMS={settings.EMBED['dims']} ama '{settings.EMBED['model']}' "
                f"{len(vectors[0])} boyutlu vektor uretiyor. .env icinde EMBED_DIMS'i "
                f"{len(vectors[0])} yapip `python manage.py es_setup --recreate` calistirin."
            )

        for c, v in zip(group, vectors):
            actions.append({"_index": es_index.index_name(), "_id": c["chunk_id"], **c, "embedding": v})
        say(f"  {min(i + batch, len(chunks))}/{len(chunks)}")

    ok, errors = bulk(es, actions, refresh=True, raise_on_error=False)
    if errors:
        say(f"UYARI: {len(errors)} parca indekslenemedi. Ilki: {errors[0]}")

    Document.objects.update_or_create(
        slug=slug,
        defaults={
            "title": title,
            "doc_type": doc_type,
            "source_path": source_path,
            "chunk_count": ok,
        },
    )
    return ok
