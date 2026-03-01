import os
from pathlib import Path

try:
    from backend.core.ocr_engine import extract_text_from_image
    from backend.utils.chunker import chunk_text
    from backend.core.embeddings import embed_texts
    from backend.core.retrieval import add_to_index
    from backend.utils.file_io import save_temp_file
except ImportError:
    from core.ocr_engine import extract_text_from_image
    from utils.chunker import chunk_text
    from core.embeddings import embed_texts
    from core.retrieval import add_to_index
    from utils.file_io import save_temp_file

# Get backend directory for path resolution
BACKEND_DIR = Path(__file__).parent.parent
UPLOAD_DIR = BACKEND_DIR / "data" / "uploads"

def ingest_image(image_bytes, filename):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # Save original image
    file_path = save_temp_file(str(UPLOAD_DIR), image_bytes, suffix=".png")

    # OCR
    text = extract_text_from_image(image_bytes)

    if not text.strip():
        return {"status": "error", "message": "Unable to extract text from image"}

    # Chunk text
    chunks = chunk_text(text)

    # Embed chunks
    embeddings = embed_texts(chunks)

    metadata_entries = []
    for i, chunk in enumerate(chunks):
        metadata_entries.append({
            "filename": filename,
            "chunk_index": i,
            "text": chunk,
            "source": "image"
        })

    add_to_index(embeddings, metadata_entries)

    return {"status": "success", "chunks_added": len(chunks), "file_path": file_path}
