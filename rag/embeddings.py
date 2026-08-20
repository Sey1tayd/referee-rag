"""Query/passage embedding.

Uses intfloat/multilingual-e5-base by default: 768 dims, genuinely good at
Turkish, ~1.1GB, and fast enough on plain CPU that self-hosting it (locally or
on Railway) costs nothing meaningful. E5 models REQUIRE the "query: " /
"passage: " prefixes -- dropping them measurably hurts recall.
"""

import logging
import threading

from django.conf import settings

log = logging.getLogger(__name__)

_model = None
_lock = threading.Lock()


def get_model():
    """Lazily load the encoder. Kept lazy so `manage.py` commands that don't
    need embeddings (and the Django autoreloader) don't pay the load cost."""
    global _model
    if _model is None:
        with _lock:
            if _model is None:
                from sentence_transformers import SentenceTransformer

                name = settings.EMBED["model"]
                log.info("Loading embedding model %s ...", name)
                _model = SentenceTransformer(name, device="cpu")
    return _model


def _encode(texts, prefix):
    model = get_model()
    prefixed = [f"{prefix}{t}" for t in texts]
    vectors = model.encode(
        prefixed,
        normalize_embeddings=True,  # cosine similarity in ES becomes a dot product
        batch_size=16,
        show_progress_bar=False,
    )
    return [v.tolist() for v in vectors]


def embed_passages(texts):
    return _encode(texts, "passage: ")


def embed_query(text):
    return _encode([text], "query: ")[0]


def dims():
    return settings.EMBED["dims"]
