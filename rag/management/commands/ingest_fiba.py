"""Ingest the official FIBA source documents (data/*.json) directly, bypassing
the regex-based article chunker.

Why not the generic `ingest` command: these files are already structured as
kural -> madde -> fikra (and madde -> olay for OBRI), so parsing the JSON
gives clean, precisely-cited chunks -- one per fikra / official-interpretation
case -- instead of relying on "MADDE N" / "N.N" pattern matching on a text
rendering of the same data.

This is the authoritative source going forward: it replaces whatever sample
"kurallar" document was previously indexed under the same slugs.
"""

import json
import re
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from rag.ingestion import index_chunks
from rag.models import Document

MADDE_IN_ALAN_RE = re.compile(r"Madde\s+([\d.]+)")


def _load(path):
    if not path.exists():
        raise CommandError(f"Dosya bulunamadi: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def build_kurallar_chunks(data, slug, title):
    chunks = []
    for kural in data.get("kurallar", []):
        for madde in kural.get("maddeler", []):
            madde_no = madde.get("madde_no")
            madde_adi = madde.get("madde_adi") or ""

            for fikra in madde.get("fikralar", []):
                fikra_no = str(fikra.get("fikra_no") or madde_no)
                metin = (fikra.get("metin") or "").strip()
                if not metin:
                    continue
                baslik = fikra.get("baslik") or ""
                heading = f"{madde_adi} — {baslik}" if baslik else madde_adi
                chunks.append(
                    {
                        "chunk_id": f"{slug}:{fikra_no}:fikra",
                        "doc_slug": slug,
                        "doc_type": Document.KURALLAR,
                        "doc_title": title,
                        "article_no": fikra_no,
                        "heading": heading,
                        "text": metin,
                        "page": None,
                        "position": len(chunks) + 1,
                    }
                )

            for label, key in (("Cezalar", "cezalar"), ("Prosedürler", "prosedurler")):
                items = [str(x).strip() for x in (madde.get(key) or []) if str(x).strip()]
                if not items:
                    continue
                chunks.append(
                    {
                        "chunk_id": f"{slug}:{madde_no}:{key}",
                        "doc_slug": slug,
                        "doc_type": Document.KURALLAR,
                        "doc_title": title,
                        "article_no": str(madde_no),
                        "heading": f"{madde_adi} — {label}",
                        "text": "\n".join(items),
                        "page": None,
                        "position": len(chunks) + 1,
                    }
                )
    return chunks


def build_obri_chunks(data, slug, title):
    chunks = []
    for madde in data.get("maddeler", []):
        madde_no = madde.get("madde_no_2026") or madde.get("madde_no_2024")
        madde_adi = madde.get("madde_adi") or ""

        for olay in madde.get("olaylar", []):
            olay_kodu = olay.get("olay_kodu") or str(len(chunks) + 1)
            metin = (olay.get("metin") or "").strip()
            if not metin:
                continue
            yorum = (olay.get("yorum") or "").strip()
            text = f"{metin}\n\nYORUM: {yorum}" if yorum else metin
            tur = olay.get("tur") or ""
            chunks.append(
                {
                    "chunk_id": f"{slug}:{olay_kodu}",
                    "doc_slug": slug,
                    "doc_type": Document.YORUM,
                    "doc_title": title,
                    "article_no": str(madde_no) if madde_no else None,
                    "heading": f"{madde_adi} — Olay {olay_kodu}" + (f" ({tur})" if tur else ""),
                    "text": text,
                    "page": None,
                    "position": len(chunks) + 1,
                }
            )
    return chunks


def build_degisiklikler_chunks(data, slug, title):
    chunks = []
    for item in data.get("onemli_yenilikler", []):
        alan = (item.get("alan") or "").strip()
        degisiklik = (item.get("degisiklik") or "").strip()
        if not degisiklik:
            continue
        m = MADDE_IN_ALAN_RE.search(alan)
        chunks.append(
            {
                "chunk_id": f"{slug}:{len(chunks) + 1}",
                "doc_slug": slug,
                "doc_type": Document.KURALLAR,
                "doc_title": title,
                "article_no": m.group(1) if m else None,
                "heading": f"2026 Kural Değişikliği — {alan}" if alan else "2026 Kural Değişikliği",
                "text": degisiklik,
                "page": None,
                "position": len(chunks) + 1,
            }
        )
    return chunks


SOURCES = [
    dict(
        filename="fiba_resmi_basketbol_kurallari_2026.json",
        slug="kurallar",
        title="FIBA Resmi Basketbol Kuralları 2026",
        build=build_kurallar_chunks,
    ),
    dict(
        filename="fiba_resmi_yorumlar_obri.json",
        slug="obri-yorumlar",
        title="FIBA Resmi Basketbol Kuralları Resmi Yorumları (OBRI)",
        build=build_obri_chunks,
    ),
    dict(
        filename="fiba_2026_kural_degisiklikleri_ve_karsilastirma.json",
        slug="degisiklikler-2026",
        title="2024 → 2026 Kural Değişiklikleri Özeti",
        build=build_degisiklikler_chunks,
    ),
]


class Command(BaseCommand):
    help = "data/ altindaki resmi FIBA JSON kaynaklarini (kurallar, OBRI yorumlar, degisiklik ozeti) indeksle."

    def add_arguments(self, parser):
        parser.add_argument("--data-dir", help="Varsayilan: settings.DATA_DIR")
        parser.add_argument("--batch", type=int, default=32)
        parser.add_argument("--dry-run", action="store_true")
        parser.add_argument(
            "--only",
            choices=[s["slug"] for s in SOURCES],
            help="Sadece tek bir kaynagi indeksle",
        )

    def handle(self, *args, **opts):
        data_dir = Path(opts["data_dir"]) if opts["data_dir"] else settings.DATA_DIR
        sources = [s for s in SOURCES if not opts["only"] or s["slug"] == opts["only"]]

        for src in sources:
            path = data_dir / src["filename"]
            self.stdout.write(f"Okunuyor: {path.name}")
            data = _load(path)
            chunks = src["build"](data, src["slug"], src["title"])
            with_article = sum(1 for c in chunks if c["article_no"])
            self.stdout.write(f"  {len(chunks)} parca uretildi ({with_article} madde numarali).")

            if opts["dry_run"]:
                for c in chunks[:3]:
                    self.stdout.write(self.style.WARNING(f"  --- Madde {c['article_no']}: {c['heading']} ---"))
                    self.stdout.write(f"  {c['text'][:300]}")
                continue

            ok = index_chunks(
                chunks,
                slug=src["slug"],
                title=src["title"],
                doc_type=chunks[0]["doc_type"] if chunks else Document.KURALLAR,
                source_path=str(path),
                batch=opts["batch"],
                stdout=self.stdout,
            )
            self.stdout.write(self.style.SUCCESS(f"'{src['title']}' indekslendi: {ok} parca.\n"))
