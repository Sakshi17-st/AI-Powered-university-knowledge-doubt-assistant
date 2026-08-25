from app.agent.tools import StudyTools
from app.rag.pipeline import source_for
class StudyPlanWorkflow:
    """Explicit tool-using workflow: retrieve syllabus, extract topics, group workload, plan days."""
    def __init__(self, tools=None): self.tools=tools or StudyTools()
    def create(self, subject: str, days: int):
        results=self.tools.syllabus_search(subject) or self.tools.topic_search(subject)
        if not results: return [], []
        topics=[]
        for result in results:
            for sentence in result["text"].split("."):
                if "Unit " in sentence and sentence.strip() not in topics: topics.append(sentence.strip())
        if not topics: topics=[r["text"][:180] for r in results]
        plan=[]
        for day in range(1,days+1):
            assigned=topics[day-1::days] or [topics[(day-1)%len(topics)]]
            plan.append({"day":day,"focus":assigned,"activities":["Read the listed syllabus topics", "Make concise notes and solve one practice question", "Review previous-day notes"]})
        return plan, [source_for(r) for r in results]
