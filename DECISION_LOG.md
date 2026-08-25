# Engineering decision log

| Decision | Reason | Alternative | Why rejected |
|---|---|---|---|
| Python | Mature document/API ecosystem | JavaScript-only | Would split the ML/data pipeline |
| FastAPI | Typed validation and OpenAPI | Flask | Less built-in schema support |
| ChromaDB local vector database | Persistent, reproducible similarity search | Managed vector DB | Adds credentials/operations for sample data |
| Hash embedding | Offline deterministic testing | sentence-transformers | Larger model download/resource footprint for starter |
| OpenAI-compatible LLM client | Provider portability | hard-coded vendor SDK | Vendor lock-in |
| RAG | Source-grounded changing knowledge | fine-tuning | Requires more data and loses citation freshness |
| Tool workflow agent | Auditable syllabus-based planning | agent framework | Unnecessary dependency for four deterministic steps |
| Static HTML UI | Small reliable frontend | React | Extra build toolchain not justified |
| Docker | Reproducible runtime | local-only instructions | Inconsistent environments |
| pytest mocks | Deterministic/no paid API calls | live LLM tests | Cost and flakiness |
