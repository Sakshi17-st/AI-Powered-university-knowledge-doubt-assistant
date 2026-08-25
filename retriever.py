from app.core.config import TOP_K
from app.rag.vector_store import VectorStore
class Retriever:
    def __init__(self, store=None): self.store=store or VectorStore().load()
    def retrieve(self, question, top_k=TOP_K):
        return [{**item, "score": round(score, 3)} for item,score in self.store.search(question, top_k) if score > 0.05]
