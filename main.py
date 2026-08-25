from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes import router
from app.core.logging import configure_logging
from app.data.ingestion import ingest
from app.rag.vector_store import VectorStore
from app.rag import retriever, pipeline
from app.core.config import ROOT
configure_logging()
if not __import__('app.core.config',fromlist=['PROCESSED_DATA']).PROCESSED_DATA.exists(): ingest()
# Recreate singletons after initial ingestion.
from app.api import routes
routes.rag = pipeline.RAGPipeline(retriever.Retriever(VectorStore().load()))
app=FastAPI(title="Codenixia University Knowledge Assistant", version="1.0.0")
app.include_router(router)
app.mount("/", StaticFiles(directory=str(ROOT / "frontend"), html=True), name="frontend")
