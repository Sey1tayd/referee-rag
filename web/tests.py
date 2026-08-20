from unittest import mock

from django.test import TestCase
from django.urls import reverse

from rag import agents
from rag.models import Query

FAKE = {
    "event": "olay",
    "context": {},
    "plan": {
        "normalized_event": "oyuncu itiraz etti",
        "actors": ["oyuncu"],
        "key_terms": ["itiraz"],
        "target_docs": ["kurallar"],
        "queries": ["itiraz"],
        "degraded": False,
    },
    "hits": [
        {
            "doc_type": "kurallar",
            "article_no": "36",
            "doc_title": "Kurallar",
            "heading": "Teknik faul",
            "text": "İtiraz teknik fauldür.",
            "page": 12,
            "rrf_score": 0.03,
            "matched_by": "her ikisi",
            "highlight": ["<em>itiraz</em>"],
            "chunk_id": "k:36:1",
        }
    ],
    "verdict": {
        "ozet": "Oyuncu hakeme itiraz etti.",
        "sonuc": "Teknik faul verilir.",
        "olasi_yaptirimlar": ["Bir serbest atış"],
        "guven": "yuksek",
        "yetersiz_dayanak": False,
        "dayanak_maddeler": [{"belge": "kurallar", "madde": "36", "alinti": "İtiraz teknik fauldür."}],
    },
    "llm": {"backend": "ollama", "model": "qwen2.5:7b-instruct", "is_stub": False},
    "took_ms": 1200,
}

EVENT = "Oyuncu hakeme itiraz etti ve topu tribüne fırlattı."


class ViewTests(TestCase):
    def test_pages_render(self):
        for name in ["web:index", "web:status", "web:history"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_short_event_is_rejected_and_not_logged(self):
        r = self.client.post(reverse("web:index"), {"event": "faul"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "ayrıntılı")
        self.assertEqual(Query.objects.count(), 0)

    def test_successful_analysis_renders_verdict_and_citations(self):
        with mock.patch.object(agents, "analyze", return_value=FAKE):
            r = self.client.post(reverse("web:index"), {"event": EVENT})
        self.assertContains(r, "Teknik faul verilir.")
        self.assertContains(r, "Madde 36")
        self.assertContains(r, "her ikisi")

    def test_analysis_is_logged_for_audit(self):
        with mock.patch.object(agents, "analyze", return_value=FAKE):
            self.client.post(reverse("web:index"), {"event": EVENT})
        q = Query.objects.get()
        self.assertEqual(q.verdict["sonuc"], "Teknik faul verilir.")
        self.assertEqual(q.llm_backend, "ollama:qwen2.5:7b-instruct")

    def test_optional_context_reaches_the_pipeline(self):
        with mock.patch.object(agents, "analyze", return_value=FAKE) as an:
            self.client.post(
                reverse("web:index"),
                {"event": EVENT, "periyot": "4. periyot 00:38", "kisi": "antrenör"},
            )
        ctx = an.call_args.args[1]
        self.assertEqual(ctx["Periyot/süre"], "4. periyot 00:38")
        self.assertEqual(ctx["İlgili kişi"], "antrenör")

    def test_blank_context_fields_are_dropped(self):
        with mock.patch.object(agents, "analyze", return_value=FAKE) as an:
            self.client.post(reverse("web:index"), {"event": EVENT, "periyot": "", "kisi": ""})
        self.assertEqual(an.call_args.args[1], {})

    def test_history_detail_replays_a_stored_query(self):
        q = Query.objects.create(
            event_text="olay",
            plan=FAKE["plan"],
            hits=FAKE["hits"],
            verdict=FAKE["verdict"],
            llm_backend="stub:-",
            took_ms=5,
        )
        r = self.client.get(reverse("web:history_detail", args=[q.pk]))
        self.assertContains(r, "Teknik faul verilir.")
