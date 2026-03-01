import os
import json
import faiss
from pathlib import Path

try:
    from backend.core.embeddings import embed_query
except ImportError:
    from core.embeddings import embed_query

# Get backend directory for path resolution
BACKEND_DIR = Path(__file__).parent.parent
INDEX_DIR = BACKEND_DIR / "data" / "index"
INDEX_PATH = INDEX_DIR / "index.faiss"
METADATA_PATH = INDEX_DIR / "metadata.json"

EMBED_DIM = 384  # MiniLM model dimension

def load_index_and_metadata():
    if not os.path.exists(INDEX_PATH):
        index = faiss.IndexFlatL2(EMBED_DIM)
        metadata = []
        return index, metadata

    index = faiss.read_index(str(INDEX_PATH))

    if not os.path.exists(METADATA_PATH):
        metadata = []
    else:
        with open(METADATA_PATH, "r", encoding="utf-8") as f:
            metadata = json.load(f)

    return index, metadata

def save_index_and_metadata(index, metadata):
    os.makedirs(INDEX_DIR, exist_ok=True)
    faiss.write_index(index, str(INDEX_PATH))

    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

def add_to_index(embeddings, metadata_entries):
    index, metadata = load_index_and_metadata()

    index.add(embeddings)
    metadata.extend(metadata_entries)

    save_index_and_metadata(index, metadata)
    return True

def search_index(query, top_k=5):
    index, metadata = load_index_and_metadata()

    if index.ntotal == 0:
        return []

    q_vec = embed_query(query).reshape(1, -1)

    distances, ids = index.search(q_vec, top_k)

    results = []
    for i, idx in enumerate(ids[0]):
        if idx == -1 or idx >= len(metadata):
            continue
        entry = metadata[idx].copy()
        entry["score"] = float(distances[0][i])
        results.append(entry)

    return results
