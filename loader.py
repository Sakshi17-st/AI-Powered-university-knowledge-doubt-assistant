from pathlib import Path
from pypdf import PdfReader

SUPPORTED = {".txt", ".md", ".pdf", ".json"}

def load_document(path: Path) -> list[tuple[str, int | None]]:
    if path.suffix.lower() not in SUPPORTED:
        raise ValueError(f"Unsupported file type: {path.suffix}")
    if path.suffix.lower() == ".pdf":
        return [(page.extract_text() or "", index + 1) for index, page in enumerate(PdfReader(str(path)).pages)]
    try:
        return [(path.read_text(encoding="utf-8"), None)]
    except UnicodeDecodeError as exc:
        raise ValueError("Document is not valid UTF-8 text") from exc
