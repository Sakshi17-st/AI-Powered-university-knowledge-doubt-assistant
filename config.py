from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[2]
RAW_DATA = ROOT / "data" / "raw"
PROCESSED_DATA = ROOT / "data" / "processed" / "chunks.jsonl"
CHROMA_PATH = Path(os.getenv("CHROMA_PATH", ROOT / "chroma_db"))
TOP_K = int(os.getenv("RETRIEVAL_TOP_K", "4"))
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock").lower()
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/")
