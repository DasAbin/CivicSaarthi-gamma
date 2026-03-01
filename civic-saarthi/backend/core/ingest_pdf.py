import os
import io
from pathlib import Path
from pypdf import PdfReader

try:
    from backend.utils.chunker import chunk_text
    from backend.core.embeddings import embed_texts
    from backend.core.retrieval import add_to_index
    from backend.utils.file_io import save_temp_file
except ImportError:
    from utils.chunker import chunk_text
    from core.embeddings import embed_texts
    from core.retrieval import add_to_index
    from utils.file_io import save_temp_file

# Get backend directory for path resolution
BACKEND_DIR = Path(__file__).parent.parent
UPLOAD_DIR = BACKEND_DIR / "data" / "uploads"

def extract_text_from_pdf(pdf_bytes: bytes):
    reader = PdfReader(io.BytesIO(pdf_bytes))
    full_text = ""

    for page in reader.pages:
        try:
            text = page.extract_text() or ""
            full_text += text + "\n"
        except:
            continue

    return full_text

def ingest_pdf(pdf_bytes: bytes, filename: str):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # Save original PDF
    file_path = save_temp_file(str(UPLOAD_DIR), pdf_bytes, suffix=".pdf")

    # Extract text
    text = extract_text_from_pdf(pdf_bytes)

    if not text.strip():
        return {"status": "error", "message": "PDF contains no extractable text"}

    # Chunk text
    chunks = chunk_text(text)

    # Embed chunks
    embeddings = embed_texts(chunks)

    # Build metadata for FAISS
    metadata_entries = []
    for i, chunk in enumerate(chunks):
        metadata_entries.append({
            "filename": filename,
            "chunk_index": i,
            "text": chunk
        })

    # Add to FAISS
    add_to_index(embeddings, metadata_entries)

    return {
        "status": "success",
        "file_path": file_path,
        "chunks_added": len(chunks)
    }
