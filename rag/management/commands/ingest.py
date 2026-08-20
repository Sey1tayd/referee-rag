import re
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.utils.text import slugify

from rag import chunking
from rag.ingestion import index_chunks


def read_pdf(path):
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        pages.append((i, page.extract_text() or ""))
    text = "\n".join(t for _, t in pages)
    return text, pages


def read_text(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    return text, [(1, text)]


class Command(BaseCommand):
    help = "Bir belgeyi parcalara ayirip Elasticsearch'e indeksle (PDF / TXT / MD)."

    def add_arguments(self, parser):
        parser.add_argument("path", help="Belge yolu (.pdf, .txt, .md)")
        parser.add_argument("--doc-type", required=True, choices=["kurallar", "disiplin", "yorum"])
        parser.add_argument("--title", help="Belge basligi (varsayilan: dosya adi)")
        parser.add_argument("--slug", help="Benzersiz kisa ad (varsayilan: dosya adindan)")
        parser.add_argument("--batch", type=int, default=32, help="Embedding batch boyutu")
        parser.add_argument("--dry-run", action="store_true", help="Indeksleme, sadece parcalari goster")

    def handle(self, *args, **opts):
        path = Path(opts["path"])
        if not path.exists():
            raise CommandError(f"Dosya bulunamadi: {path}")

        title = opts["title"] or path.stem
        slug = opts["slug"] or slugify(path.stem)[:40] or "belge"
        doc_type = opts["doc_type"]

        self.stdout.write(f"Okunuyor: {path.name}")
        if path.suffix.lower() == ".pdf":
            text, pages = read_pdf(path)
        else:
            text, pages = read_text(path)

        if len(re.sub(r"\s", "", text)) < 200:
            raise CommandError(
                "Belgeden neredeyse hic metin cikmadi. PDF taranmis (goruntu) olabilir; "
                "once OCR gerekir."
            )

        chunks = chunking.chunk_document(text, slug, doc_type, title, page_map=pages)
        if not chunks:
            raise CommandError("Hicbir parca uretilemedi.")

        with_article = sum(1 for c in chunks if c["article_no"])
        self.stdout.write(
            f"{len(chunks)} parca uretildi ({with_article} tanesi madde numarali)."
        )

        if opts["dry_run"]:
            for c in chunks[:5]:
                self.stdout.write(self.style.WARNING(f"\n--- Madde {c['article_no']} | s.{c['page']} ---"))
                self.stdout.write(c["text"][:400])
            return

        ok = index_chunks(
            chunks,
            slug=slug,
            title=title,
            doc_type=doc_type,
            source_path=str(path),
            batch=opts["batch"],
            stdout=self.stdout,
        )
        self.stdout.write(self.style.SUCCESS(f"'{title}' indekslendi: {ok} parca."))
