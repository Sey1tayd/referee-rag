import logging
import os
import sys
import threading

from django.apps import AppConfig

log = logging.getLogger(__name__)


class RagConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "rag"
    verbose_name = "RAG / Arama"

    def ready(self):
        self._maybe_preload_embeddings()

    def _maybe_preload_embeddings(self):
        """Load the encoder in the background at startup.

        Cold-loading multilingual-e5 takes ~15s. Without this the *first* user
        query pays that cost and the page looks hung. Only worth doing in a
        process that will actually serve requests -- not in `migrate`, `test`,
        or `ingest`, where it would just slow the command down.
        """
        if os.environ.get("EMBED_PRELOAD", "1") != "1":
            return

        is_runserver = "runserver" in sys.argv
        is_wsgi = not any(a.endswith("manage.py") for a in sys.argv[:1])
        if not (is_runserver or is_wsgi):
            return

        # Under the autoreloader, ready() fires in both the watcher and the
        # worker; only the worker (RUN_MAIN=true) serves requests.
        if is_runserver and os.environ.get("RUN_MAIN") != "true":
            return

        def _load():
            try:
                from .embeddings import get_model

                get_model()
                log.info("Embedding model ready.")
            except Exception as exc:
                # Never block startup on this -- retrieval degrades to
                # keyword-only and the UI says so.
                log.warning("Embedding preload failed (%s); will retry on first query.", exc)

        threading.Thread(target=_load, name="embed-preload", daemon=True).start()
