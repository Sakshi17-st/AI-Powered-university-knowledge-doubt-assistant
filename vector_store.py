import json
import chromadb
from app.core.config import PROCESSED_DATA, CHROMA_PATH
from app.rag.embeddings import EmbeddingService
class VectorStore:
    """ChromaDB-backed local vector store with deterministic local embeddings."""
    def __init__(self): self.embedder=EmbeddingService(); self.records=[]; self.collection=None
    def load(self):
        self.records=[]
        if PROCESSED_DATA.exists():
            for line in PROCESSED_DATA.read_text(encoding="utf-8").splitlines():
                r=json.loads(line); r["embedding"]=self.embedder.embed(r["text"]); self.records.append(r)
        # Rebuild only from reproducible processed data; Chroma persists on disk between API restarts.
        client=chromadb.PersistentClient(path=str(CHROMA_PATH))
        try: client.delete_collection("university_chunks")
        except Exception: pass
        self.collection=client.get_or_create_collection("university_chunks", metadata={"hnsw:space":"cosine"})
        if self.records:
            self.collection.add(ids=[r["id"] for r in self.records], documents=[r["text"] for r in self.records], metadatas=[r["metadata"] for r in self.records], embeddings=[r["embedding"] for r in self.records])
        return self
    def search(self, query: str, limit: int=4):
        if not self.collection: return []
        result=self.collection.query(query_embeddings=[self.embedder.embed(query)], n_results=min(limit, max(1,len(self.records))), include=["documents","metadatas","distances"])
        return [({"id": "", "text":doc, "metadata":meta}, 1-float(distance)) for doc,meta,distance in zip(result["documents"][0],result["metadatas"][0],result["distances"][0])]
