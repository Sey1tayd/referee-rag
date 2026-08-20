# DYS — Basketbol Kural & Disiplin Asistanı

Describe what happened in a match; the system searches **two Turkish regulation
documents** (Oyun Kuralları + Disiplin Yönetmeliği) and returns a grounded,
article-cited assessment of the consequences.

```
event text
   │
   ├─▶ Agent 1 (planner) ──▶ rulebook vocabulary + 2-4 search queries + doc filter
   │                                   │
   │                          OpenSearch (hybrid)
   │                          ├─ BM25   (Turkish analyzer, stemmed + unstemmed)
   │                          └─ kNN    (multilingual-e5 dense vectors)
   │                          └─ RRF fusion in Python
   │                                   │
   └─▶ Agent 2 (verdict) ◀────── retrieved articles only
                    │
              cited answer + confidence + missing-info questions
```

**Why two agents.** Agent 1 rewrites a referee's plain-language description
("oyuncu hakeme bağırdı") into rulebook terms ("hakem kararına itiraz, teknik
faul") — that translation step is where single-shot RAG loses recall. Agent 2
never sees the corpus, only the retrieved passages, so it cannot invent an
article number that doesn't exist.

---

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate                      # Windows
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt

copy .env.example .env                       # Windows
docker compose up -d opensearch
python manage.py migrate
python manage.py es_setup
```

Index the sample documents to try the pipeline immediately:

```bash
python manage.py ingest data/samples/ornek_oyun_kurallari.txt --doc-type kurallar --title "Örnek Oyun Kuralları"
python manage.py ingest data/samples/ornek_disiplin_yonetmeligi.txt --doc-type disiplin --title "Örnek Disiplin Yönetmeliği"
python manage.py runserver
```

Then swap in the real TBF PDFs:

```bash
python manage.py ingest data/raw/oyun_kurallari.pdf --doc-type kurallar --title "Basketbol Oyun Kuralları 2024"
python manage.py ingest data/raw/disiplin_yonetmeligi.pdf --doc-type disiplin --title "TBF Disiplin Yönetmeliği"
```

Re-ingesting the same `--slug` deletes the old chunks first, so it is safe to
re-run after the regulations are updated.

CLI test without the UI:

```bash
python manage.py ask "Oyuncu faul kararına itiraz edip topu tribüne fırlattı"
```

---

## The LLM backend

Set `LLM_BACKEND` in `.env`. Nothing above `rag/llm.py` knows where the model runs.

| Value | Runs where | Notes |
|---|---|---|
| `auto` | — | Uses `LLM_BASE_URL` if set, else local Ollama, else `stub`. Default. |
| `ollama` | your machine | `ollama pull qwen2.5:7b-instruct`. Free, good Turkish. |
| `openai` | anywhere | Any OpenAI-compatible `/chat/completions`: Groq, OpenRouter, or your own llama.cpp/vLLM server. Set `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL`. |
| `stub` | — | No model. Search + article list still work; no interpretation. Useful for UI work. |

`PLANNER_MODEL` lets Agent 1 run on a smaller/cheaper model than Agent 2 — the
planner's job is easy, the verdict's is not.

**Turkish matters here.** Sub-3B models handle Turkish regulatory language
poorly. Qwen2.5-7B-Instruct is the smallest one worth using; below that the
retrieval stays fine but the verdict gets unreliable.

---

## Self-hosting the model on Railway

Two different models, opposite cost profiles — don't treat them as one decision.

**Embedding model — self-host it, genuinely free.**
`multilingual-e5-base` is ~1.1GB and encodes a query in ~200ms on CPU. It's
baked into the Dockerfile and runs inside the Django service. No API, no extra
cost. This is already how the project is set up.

**Generation model — measure before committing.**
Railway has **no GPU**. Real numbers for a 7B Q4 model on shared vCPU:

| | Railway CPU self-host | Hosted API (Groq free tier) |
|---|---|---|
| Speed | ~2–5 tok/s → **2–4 min per verdict** | ~2–5 seconds |
| RAM | ~6–8 GB always-on | 0 |
| Monthly cost | Railway bills RAM+vCPU by the minute; an always-on 8GB service runs well into **$50–100/mo** | $0 on free tier |

So "no API cost" is not "no cost", and it is much slower. `deploy/llamacpp/`
contains a working Dockerfile if you want it anyway — it exposes an
OpenAI-compatible API, so you only change env vars:

```
LLM_BACKEND=openai
LLM_BASE_URL=https://<llama-service>.up.railway.app/v1
LLM_MODEL=qwen2.5-7b-instruct
```

**Recommendation:** local Ollama for development, a free-tier hosted API for the
deployed app, and keep the llama.cpp service as a drop-in if you later need the
data never to leave your infrastructure.

---

## OpenSearch notes

- **Turkish analysis** uses two analyzers on every text field: `tr_text`
  (lowercase → stopwords → Turkish stemmer → asciifolding) for recall, and
  `tr_plain` (unstemmed) for terms the stemmer mangles — article numbers,
  fixed phrases like "teknik faul". BM25 searches both.
- **Hybrid fusion is done in Python**, not by a built-in `rrf` retriever, so it
  works the same regardless of which search cluster license/tier is in play.
  `rag/retrieval.py::rrf_fuse` does the fusion.
- **We target OpenSearch specifically**, not Elasticsearch: the free hosted
  tier this project runs on (Bonsai's sandbox) serves OpenSearch, and
  `elasticsearch-py` v8 refuses to talk to a non-Elastic-branded server.
- **In production**, the cluster needs ~2GB RAM. On Railway either run the
  official OpenSearch image as its own service or point `ES_URL` at a hosted
  OpenSearch (e.g. Bonsai).

## Chunking

`rag/chunking.py` splits on article boundaries (`MADDE 12`, `KURAL 4`, `12.4.1`)
rather than fixed windows, because a verdict has to cite an article number.
Over-long articles are split on sentence boundaries with overlap. If a PDF is a
scan, `ingest` fails loudly instead of indexing empty text — run OCR first.

## Layout

```
dys/          Django project settings
rag/          the engine: chunking, embeddings, ES index, retrieval, llm, agents
  management/commands/  es_setup · ingest · ask
web/          Django UI: event form, verdict view, retrieved-article inspector
data/samples/ synthetic Turkish test documents (not official text)
deploy/       optional self-hosted llama.cpp service for Railway
```

## Disclaimer

Answers are grounded only in the indexed documents and are **not binding
decisions**. Final authority rests with the competent disciplinary board.
