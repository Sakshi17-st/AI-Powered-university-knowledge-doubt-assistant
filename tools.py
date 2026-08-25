from app.rag.pipeline import RAGPipeline
class StudyTools:
    def __init__(self, rag=None): self.rag=rag or RAGPipeline()
    def syllabus_search(self, subject): return self.rag.search(f"{subject} syllabus units topics", 8)
    def topic_search(self, subject): return self.rag.search(subject, 8)
