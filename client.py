import httpx
from app.core.config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL, LLM_PROVIDER
class LLMError(RuntimeError): pass
class LLMClient:
    def complete(self, system: str, user: str) -> str:
        if LLM_PROVIDER == "mock": return ""
        if not LLM_API_KEY: raise LLMError("LLM is not configured")
        try:
            response=httpx.post(f"{LLM_BASE_URL}/chat/completions", headers={"Authorization":f"Bearer {LLM_API_KEY}"}, json={"model":LLM_MODEL,"messages":[{"role":"system","content":system},{"role":"user","content":user}],"temperature":0.2}, timeout=25)
            response.raise_for_status(); return response.json()["choices"][0]["message"]["content"]
        except (httpx.HTTPError, KeyError, IndexError) as exc: raise LLMError("LLM request failed") from exc
