from django.db import models


class Document(models.Model):
    """A source regulation document. The text itself lives in Elasticsearch;
    this table only tracks what was ingested, when, and from where."""

    KURALLAR = "kurallar"
    DISIPLIN = "disiplin"
    YORUM = "yorum"
    DOC_TYPES = [
        (KURALLAR, "Oyun Kuralları"),
        (DISIPLIN, "Disiplin / Yükümlülükler"),
        (YORUM, "Resmi Yorumlar (OBRI)"),
    ]

    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=255)
    doc_type = models.CharField(max_length=32, choices=DOC_TYPES)
    source_path = models.CharField(max_length=512, blank=True)
    version = models.CharField(max_length=64, blank=True)
    chunk_count = models.IntegerField(default=0)
    ingested_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.get_doc_type_display()})"


class Query(models.Model):
    """Audit log: what was asked, what was retrieved, what the agents answered."""

    event_text = models.TextField()
    plan = models.JSONField(null=True, blank=True)
    hits = models.JSONField(null=True, blank=True)
    verdict = models.JSONField(null=True, blank=True)
    llm_backend = models.CharField(max_length=64, blank=True)
    took_ms = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Queries"

    def __str__(self):
        return self.event_text[:80]
