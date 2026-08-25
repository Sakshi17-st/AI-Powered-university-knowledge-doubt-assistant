"""Run: python -m app.data.ingestion"""
import json, logging
from pathlib import Path
from app.core.config import RAW_DATA, PROCESSED_DATA
from app.data.loader import load_document
from app.data.cleaner import clean_text
from app.data.chunker import chunk_text

log = logging.getLogger(__name__)
def metadata_for(path: Path, page: int | None) -> dict:
    stem = path.stem.lower()
    subject = "Deep Learning" if "deep" in stem or "syllabus" in stem else "General"
    return {"filename": path.name, "source": str(path.relative_to(RAW_DATA.parent)), "document_type": path.suffix.lstrip("."), "subject": subject, "unit": "Unknown", "page": page or 0}

def ingest() -> list[dict]:
    RAW_DATA.mkdir(parents=True, exist_ok=True); PROCESSED_DATA.parent.mkdir(parents=True, exist_ok=True)
    records, seen = [], set()
    for path in RAW_DATA.rglob("*"):
        if not path.is_file(): continue
        try: pages = load_document(path)
        except ValueError as exc: log.warning("Skipping %s: %s", path.name, exc); continue
        for text, page in pages:
            clean = clean_text(text)
            if not clean: log.warning("Skipping empty content: %s", path.name); continue
            for i, chunk in enumerate(chunk_text(clean)):
                key = chunk.lower()
                if key in seen: continue
                seen.add(key); meta = metadata_for(path, page); meta["chunk_index"] = i
                records.append({"id": f"{path.stem}-{page or 0}-{i}", "text": chunk, "metadata": meta})
    with PROCESSED_DATA.open("w", encoding="utf-8") as out:
        for item in records: out.write(json.dumps(item) + "\n")
    log.info("Processed %d chunks", len(records)); return records
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO); ingest()
