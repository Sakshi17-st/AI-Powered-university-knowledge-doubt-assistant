from app.rag.retriever import Retriever
def source_for(item):
    m=item["metadata"]; return {"document":m["filename"], "page":m.get("page") or None, "subject":m.get("subject"), "unit":m.get("unit"), "score":item["score"]}
class RAGPipeline:
    def __init__(self, retriever=None): self.retriever=retriever or Retriever()
    def search(self, question, top_k=4): return self.retriever.retrieve(question, top_k)
    def context(self, results): return "\n\n".join(f"[{i+1}] {r['text']}" for i,r in enumerate(results))
