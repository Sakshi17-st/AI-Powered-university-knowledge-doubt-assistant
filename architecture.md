# Architecture

```text
Student → Static responsive web UI → FastAPI validation/router
                                      ├→ RAG pipeline → local persistent processed chunks/vector similarity → optional LLM
                                      └→ Study-plan agent → syllabus_search/topic_search tools → schedule generator
                                                                   ↓
                                                        Answer or plan + source metadata → UI

Docker container: FastAPI + UI + processed data; data/chroma_db are mounted for persistence.
```

The agent is deliberately limited to planning: it retrieves the syllabus before grouping topics and scheduling days, so it has a useful, auditable multi-step role rather than an artificial chat loop.
