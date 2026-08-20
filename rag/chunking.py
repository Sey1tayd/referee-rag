"""Article-aware chunking for Turkish basketball regulations.

Rulebooks are not prose -- they are numbered articles, and a verdict has to cite
an article number. So we split on article boundaries first and only fall back to
size-based splitting inside an over-long article. Every chunk carries its
article number so the answer can cite it.
"""

import re
import unicodedata

MAX_CHARS = 1400
OVERLAP_CHARS = 200

# "MADDE 12", "Madde 12-", "KURAL 4", "Md. 33", "12.4.1", "Art. 33"
ARTICLE_RE = re.compile(
    r"(?m)^[ \t]*("
    r"(?:MADDE|Madde|MADDESI|KURAL|Kural|Md\.?|MD\.?|Art\.?|Article)\s*[-–—]?\s*\d+(?:[./]\d+)*"
    r"|\d+\.\d+(?:\.\d+){0,2}"
    r")\s*[-–—.:)]?\s*"
)

NUM_RE = re.compile(r"\d+(?:[./]\d+)*")


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("­", "")           # soft hyphen
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # de-hyphenate words broken across lines: "ihra-\ncı" -> "ihracı"
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    return text.strip()


def strip_boilerplate(text: str) -> str:
    """Drop repeated page furniture that pollutes BM25 scores."""
    lines = text.split("\n")
    counts = {}
    for ln in lines:
        s = ln.strip()
        if 0 < len(s) <= 80:
            counts[s] = counts.get(s, 0) + 1
    noisy = {s for s, c in counts.items() if c >= 5 and not ARTICLE_RE.match(s)}
    return "\n".join(ln for ln in lines if ln.strip() not in noisy)


def _split_long(text, max_chars=MAX_CHARS, overlap=OVERLAP_CHARS):
    """Split an over-long article on sentence boundaries, with overlap so a rule
    that straddles the cut is still retrievable from either side."""
    if len(text) <= max_chars:
        return [text]

    sentences = re.split(r"(?<=[.;:!?])\s+", text)
    parts, cur = [], ""
    for s in sentences:
        if cur and len(cur) + len(s) + 1 > max_chars:
            parts.append(cur.strip())
            cur = (cur[-overlap:] + " " + s) if overlap else s
        else:
            cur = f"{cur} {s}".strip()
    if cur.strip():
        parts.append(cur.strip())
    return parts


def split_articles(text: str):
    """Yield (article_no, heading, body) for each article found."""
    text = strip_boilerplate(normalize(text))
    matches = list(ARTICLE_RE.finditer(text))

    if not matches:
        # No article structure detected (scanned PDF, plain notes) -- fall back
        # to paragraph blocks so ingestion still works.
        for block in re.split(r"\n\s*\n", text):
            block = block.strip()
            if len(block) > 40:
                yield None, "", block
        return

    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        raw = text[start:end].strip()
        if len(raw) < 25:
            continue
        label = m.group(1).strip()
        num_match = NUM_RE.search(label)
        article_no = num_match.group(0) if num_match else None

        rest = raw[m.end() - m.start():].strip()
        first_line = rest.split("\n", 1)[0].strip()
        heading = first_line if 0 < len(first_line) <= 120 else ""
        yield article_no, heading, raw


def chunk_document(text, doc_slug, doc_type, doc_title, page_map=None):
    """Turn raw document text into indexable chunks."""
    chunks = []
    position = 0
    for article_no, heading, body in split_articles(text):
        for part in _split_long(body):
            position += 1
            chunks.append(
                {
                    "chunk_id": f"{doc_slug}:{article_no or 'x'}:{position}",
                    "doc_slug": doc_slug,
                    "doc_type": doc_type,
                    "doc_title": doc_title,
                    "article_no": article_no,
                    "heading": heading,
                    "text": part,
                    "page": _page_of(part, page_map),
                    "position": position,
                }
            )
    return chunks


def _page_of(part, page_map):
    """Best-effort page lookup so the UI can say 'sayfa 14'."""
    if not page_map:
        return None
    probe = re.sub(r"\s+", " ", part[:60]).strip()
    if not probe:
        return None
    for page_no, page_text in page_map:
        if probe in re.sub(r"\s+", " ", normalize(page_text)):
            return page_no
    return None
