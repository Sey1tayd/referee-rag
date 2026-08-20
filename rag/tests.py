"""Tests that run without OpenSearch or any model -- so the suite stays fast
and CI stays cheap. Search-dependent paths are covered by faking the client.
"""

from unittest import mock

from django.test import SimpleTestCase, TestCase

from rag import agents, chunking, llm, retrieval

SAMPLE = """
MADDE 36 - Teknik faul
Hakem kararlarına aşırı biçimde itiraz etmek teknik faul gerektirir.
Teknik faul kişisel faul olarak kaydedilir.

MADDE 37 - Sportmenliğe aykırı faul
Topa oynama amacı taşımayan aşırı sert temas sportmenliğe aykırı fauldür.
"""


class ChunkingTests(SimpleTestCase):
    def test_splits_on_article_boundaries(self):
        chunks = chunking.chunk_document(SAMPLE, "kur", "kurallar", "Kurallar")
        self.assertEqual([c["article_no"] for c in chunks], ["36", "37"])

    def test_captures_heading(self):
        chunks = chunking.chunk_document(SAMPLE, "kur", "kurallar", "Kurallar")
        self.assertEqual(chunks[0]["heading"], "Teknik faul")

    def test_article_text_stays_whole(self):
        chunks = chunking.chunk_document(SAMPLE, "kur", "kurallar", "Kurallar")
        self.assertIn("kişisel faul olarak kaydedilir", chunks[0]["text"])

    def test_long_article_is_split_but_keeps_its_number(self):
        long_body = "MADDE 5 - Uzun madde\n" + " ".join(f"Cümle numarası {i}." for i in range(400))
        chunks = chunking.chunk_document(long_body, "d", "disiplin", "D")
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(c["article_no"] == "5" for c in chunks))

    def test_falls_back_to_paragraphs_without_articles(self):
        # Both paragraphs must clear the 40-char floor; shorter fragments are
        # dropped on purpose (see test_drops_short_fragments).
        text = (
            "Bu bir giriş paragrafıdır ve yeterince uzundur.\n\n"
            "Bu ise ikinci paragraftır ve o da yeterince uzundur."
        )
        chunks = chunking.chunk_document(text, "x", "disiplin", "X")
        self.assertEqual(len(chunks), 2)
        self.assertIsNone(chunks[0]["article_no"])

    def test_drops_short_fragments(self):
        text = "Bu bir giriş paragrafıdır ve yeterince uzundur.\n\nKısa parça."
        chunks = chunking.chunk_document(text, "x", "disiplin", "X")
        self.assertEqual(len(chunks), 1)

    def test_dehyphenates_across_linebreaks(self):
        self.assertIn("ihracı", chunking.normalize("ihra-\ncı"))

    def test_drops_repeated_page_furniture(self):
        noisy = "\n".join(["TBF Disiplin Yönetmeliği"] * 6 + ["MADDE 1 - Amaç", "Bu yönetmeliğin amacı budur."])
        out = chunking.strip_boilerplate(noisy)
        self.assertNotIn("TBF Disiplin Yönetmeliği", out)
        self.assertIn("MADDE 1", out)


class RRFTests(SimpleTestCase):
    @staticmethod
    def _hits(*ids):
        return [{"_source": {"chunk_id": i}} for i in ids]

    def test_agreement_between_channels_beats_either_leader(self):
        # b is 2nd in both channels; a and c each lead one. Agreement should win.
        fused = retrieval.rrf_fuse([self._hits("a", "b"), self._hits("c", "b")])
        self.assertEqual(fused[0]["hit"]["_source"]["chunk_id"], "b")

    def test_deduplicates(self):
        fused = retrieval.rrf_fuse([self._hits("a", "b"), self._hits("b", "a")])
        self.assertEqual(len(fused), 2)

    def test_keeps_highlight_from_whichever_channel_had_one(self):
        bm25 = [{"_source": {"chunk_id": "a"}, "highlight": {"text": ["<em>faul</em>"]}}]
        knn = [{"_source": {"chunk_id": "a"}}]
        fused = retrieval.rrf_fuse([knn, bm25])
        self.assertIn("highlight", fused[0]["hit"])


class MatchedByTests(SimpleTestCase):
    def test_labels(self):
        self.assertEqual(retrieval._matched_by(1, 1), "her ikisi")
        self.assertEqual(retrieval._matched_by(1, None), "anahtar kelime")
        self.assertEqual(retrieval._matched_by(None, 3), "anlamsal")


class JSONParsingTests(SimpleTestCase):
    def test_plain_json(self):
        self.assertEqual(llm.parse_json('{"a": 1}'), {"a": 1})

    def test_fenced_json(self):
        self.assertEqual(llm.parse_json('```json\n{"a": 1}\n```'), {"a": 1})

    def test_json_wrapped_in_prose(self):
        # Small local models routinely do this.
        self.assertEqual(llm.parse_json('İşte cevap:\n{"a": 1}\nUmarım yardımcı olur.'), {"a": 1})

    def test_garbage_raises(self):
        with self.assertRaises(llm.LLMError):
            llm.parse_json("kesinlikle json degil")


class PlannerTests(TestCase):
    def test_raw_event_is_always_kept_as_a_query(self):
        """The planner can drift or hallucinate terms; BM25 on the user's own
        words is the safety net and must never be dropped."""
        with mock.patch.object(llm, "chat_json", return_value={"queries": ["teknik faul itiraz"]}):
            plan = agents.plan("Oyuncu hakeme bağırdı")
        self.assertIn("Oyuncu hakeme bağırdı", plan["queries"])

    def test_degrades_when_planner_fails(self):
        with mock.patch.object(llm, "chat_json", side_effect=llm.LLMError("down")):
            plan = agents.plan("Oyuncu hakeme bağırdı")
        self.assertTrue(plan["degraded"])
        self.assertEqual(plan["queries"], ["Oyuncu hakeme bağırdı"])

    def test_rejects_invalid_doc_types(self):
        payload = {"queries": ["x"], "target_docs": ["kurallar", "uydurma"]}
        with mock.patch.object(llm, "chat_json", return_value=payload):
            plan = agents.plan("olay")
        self.assertEqual(plan["target_docs"], ["kurallar"])


class VerdictTests(TestCase):
    HITS = [
        {
            "doc_type": "kurallar",
            "article_no": "36",
            "heading": "Teknik faul",
            "text": "İtiraz teknik fauldür.",
        }
    ]

    def test_passages_are_numbered_and_labelled(self):
        block = agents._format_passages(self.HITS)
        self.assertIn("[1]", block)
        self.assertIn("Oyun Kuralları / Madde 36", block)

    def test_empty_hits_produce_an_explicit_marker(self):
        self.assertIn("bulunamadı", agents._format_passages([]))

    def test_llm_failure_returns_structured_error_not_a_crash(self):
        with mock.patch.object(llm, "chat_json", side_effect=llm.LLMError("timeout")):
            out = agents.verdict("olay", {"normalized_event": "olay"}, self.HITS)
        self.assertTrue(out["yetersiz_dayanak"])
        self.assertIn("timeout", out["hata"])


class RetrievalGuardTests(TestCase):
    def test_returns_empty_when_es_is_down_without_hammering_it(self):
        with mock.patch.object(retrieval.es_index, "ping", return_value=False) as ping:
            self.assertEqual(retrieval.search(["a", "b", "c"]), [])
        self.assertEqual(ping.call_count, 1)

    def test_blank_queries_short_circuit(self):
        self.assertEqual(retrieval.search(["", "  "]), [])
