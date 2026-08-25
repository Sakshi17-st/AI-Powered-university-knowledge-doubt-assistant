from app.llm.client import LLMClient
from app.llm.prompts import SYSTEM_PROMPT
class LLMService:
    def __init__(self, client=None): self.client=client or LLMClient()
    def answer(self, question, context):
        response=self.client.complete(SYSTEM_PROMPT, f"Question: {question}\n\nContext:\n{context}")
        if response: return response
        # Offline, source-grounded fallback; does not pretend to be an LLM answer.
        return "Based on the available academic material: " + context.replace("[1] ", "", 1).split("\n\n")[0]
