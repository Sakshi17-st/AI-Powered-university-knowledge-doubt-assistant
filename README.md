# Codenixia AI-Powered University Knowledge & Doubt Assistant

A production-style, source-grounded academic assistant for university students. It ingests permitted syllabus/notes documents, retrieves relevant passages, answers questions with sources, and builds a multi-day study plan from syllabus topics. The bundled Deep Learning file is explicitly **sample/demo data**, not a university claim.

## Problem and solution

Students struggle to find material in large syllabi, understand technical concepts, verify where an answer came from, and turn a syllabus into a realistic plan. Natural-language semantic retrieval and contextual explanation are required; a fixed keyword search or a trained classifier alone cannot reliably answer open-ended questions over changing documents. The target users are college/university students. Expected outcome: contextual answers and source-referenced plans.

## Features and architecture

- Validated FastAPI endpoints: `GET /health`, `POST /ask`, `POST /search`, `POST /study-plan`.
- Reproducible pipeline: load → validate/skip malformed inputs → clean → de-duplicate → chunk → JSONL processed data → deterministic embeddings → ChromaDB similarity retrieval.
- Context-first LLM layer. `LLM_PROVIDER=mock` gives an offline source-grounded fallback; any OpenAI-compatible provider is configured with `LLM_BASE_URL`, `LLM_MODEL`, and `LLM_API_KEY`.
- Agentic planning uses `syllabus_search` and `topic_search` tools, groups retrieved units, and schedules them across requested days.
- Responsive browser UI served by FastAPI, logging, meaningful validation/errors, and source metadata.

See [architecture documentation](docs/architecture.md). Request path: **Student → UI → FastAPI validation/router → RAG or planner tools → local vector similarity / optional LLM → answer + sources → UI**.

## Data strategy and analysis

Put `.txt`, `.md`, `.json`, or text-based `.pdf` academic documents in `data/raw/`; keep only academic content and avoid personal data. Metadata records filename, source, subject heuristic, page (for PDFs), document type, and chunk index. Empty files, duplicate chunks, invalid UTF-8, unsupported formats, and PDF extraction errors are skipped with logs. Run `python -m app.data.ingestion` and `python -m app.analysis.analysis`. The analysis reports documents/pages where captured, chunk count/sizes, duplicates, and subjects. Embeddings, cosine/dot similarity scores, and retrieval evaluation demonstrate ML fundamentals; no classical model is trained because retrieval plus reasoning is the actual task. Limitation: the included lightweight hash embedding is deterministic and offline but less semantically rich than a transformer model.

## Install and run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m app.data.ingestion
uvicorn app.main:app --reload
```

Open `http://localhost:8000`; API documentation is at `/docs`.

Example:

```json
POST /ask {"question":"Explain CNN in simple language"}
POST /study-plan {"subject":"Deep Learning","days":3}
```

Responses include `answer`, `sources`, and `retrieval_used`; a plan includes `study_plan`, `sources`, and agent steps. If confidence is too low, `/ask` declines rather than fabricating a source.

## Docker and operations

`docker compose up --build` runs the app on port 8000. Copy `.env.example` to `.env` first. The image never contains secrets. Local data is mounted and persisted; for production use managed vector storage, a secret manager, authentication/rate limiting, monitoring, document access controls, worker-based ingestion, and horizontally scaled API instances. CPU-only operation is sufficient for this hash embedding demo; transformer embeddings and a remote LLM require additional RAM/network/API credentials.

## Testing, evaluation, and limitations

Run `pytest -q`. Tests mock external LLM behavior and cover health, validation, retrieval metadata, source output, plans, and LLM failure. Current retrieval evaluation is the sample suite in `data/evaluation.json`; use it to expand source/relevance checks as real academic documents arrive. RAG cannot answer facts absent from ingested text; PDF quality and embedding choice affect retrieval. No screenshots are checked in because the UI is directly runnable. The current host has no usable Python runtime or Docker daemon, so the commands were not executable here; see the debugging report.

## Engineering decisions and status

Python/FastAPI keeps ingestion and API together; local persistent ChromaDB avoids an external database service for the starter; optional OpenAI-compatible LLM avoids vendor lock-in; static UI minimizes moving parts; Docker and pytest make it reproducible. See [DECISION_LOG.md](DECISION_LOG.md), [AI_USAGE.md](AI_USAGE.md), and [DEBUGGING_REPORT.md](DEBUGGING_REPORT.md). All ten challenge milestones are implemented in this repository, subject to the documented offline embedding limitation.
