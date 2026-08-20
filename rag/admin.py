from django.contrib import admin

from .models import Document, Query


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "doc_type", "chunk_count", "ingested_at")
    list_filter = ("doc_type",)


@admin.register(Query)
class QueryAdmin(admin.ModelAdmin):
    list_display = ("__str__", "llm_backend", "took_ms", "created_at")
    readonly_fields = ("event_text", "plan", "hits", "verdict", "llm_backend", "took_ms", "created_at")
