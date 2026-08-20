import json

from django.core.management.base import BaseCommand

from rag import agents


class Command(BaseCommand):
    help = "Bir olayi komut satirindan sorgula (UI olmadan pipeline testi)."

    def add_arguments(self, parser):
        parser.add_argument("event", help="Olayin serbest metin aciklamasi")
        parser.add_argument("--json", action="store_true", help="Ham JSON ciktisi")
        parser.add_argument("--top-k", type=int)

    def handle(self, *args, **opts):
        result = agents.analyze(opts["event"], top_k=opts.get("top_k"))

        if opts["json"]:
            self.stdout.write(json.dumps(result, ensure_ascii=False, indent=2))
            return

        llm = result["llm"]
        self.stdout.write(self.style.HTTP_INFO(f"LLM: {llm['backend']} / {llm['model']}  ({result['took_ms']} ms)"))

        self.stdout.write(self.style.MIGRATE_HEADING("\n== AJAN 1: ARAMA PLANI =="))
        self.stdout.write(f"Normalize olay : {result['plan']['normalized_event']}")
        self.stdout.write(f"Hedef belgeler : {result['plan']['target_docs'] or ['kurallar', 'disiplin']}")
        for q in result["plan"]["queries"]:
            self.stdout.write(f"  sorgu > {q}")

        self.stdout.write(self.style.MIGRATE_HEADING(f"\n== ARAMA: {len(result['hits'])} sonuc =="))
        for h in result["hits"]:
            self.stdout.write(
                f"  [{h['doc_type']}] Madde {h['article_no'] or '?'} "
                f"(rrf {h['rrf_score']}, {h['matched_by']}) {h['text'][:90]}..."
            )

        v = result["verdict"]
        self.stdout.write(self.style.MIGRATE_HEADING("\n== AJAN 2: DEGERLENDIRME =="))
        if v.get("hata"):
            self.stdout.write(self.style.ERROR(v["hata"]))
            return
        self.stdout.write(f"Ozet   : {v.get('ozet', '')}")
        self.stdout.write(f"Sonuc  : {v.get('sonuc', '')}")
        for y in v.get("olasi_yaptirimlar", []):
            self.stdout.write(f"  - {y}")
        self.stdout.write(f"Guven  : {v.get('guven')}")
        for d in v.get("dayanak_maddeler", []):
            self.stdout.write(f"  dayanak: {d.get('belge')} / Madde {d.get('madde')}")
