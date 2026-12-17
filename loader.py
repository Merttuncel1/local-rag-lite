"""Load documents from a directory and split them into overlapping word chunks."""

from pathlib import Path

from pypdf import PdfReader

SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".md"}
CHUNK_SIZE = 100    # words per chunk
CHUNK_OVERLAP = 20  # words shared between consecutive chunks


def _read_file(path: Path) -> str:
    """Return the plain text content of a supported file."""
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return path.read_text(encoding="utf-8", errors="ignore")


def _chunk_words(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP):
    """Split text into chunks of `size` words, overlapping by `overlap` words."""
    words = text.split()
    step = size - overlap
    for start in range(0, len(words), step):
        chunk = words[start:start + size]
        if chunk:
            yield " ".join(chunk)
        if start + size >= len(words):
            break


def load_and_chunk(data_dir="data"):
    """Read all .pdf, .txt and .md files in `data_dir` and return a list of chunks.

    Each chunk is a dict: {"source": file_name, "text": chunk_text}.
    """
    chunks = []
    for path in sorted(Path(data_dir).iterdir()):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue
        text = _read_file(path)
        for chunk_text in _chunk_words(text):
            chunks.append({"source": path.name, "text": chunk_text})
    return chunks
