import numpy as np
from functools import lru_cache
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

@lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer(MODEL_NAME)

def embed_texts(text_list):
    model = get_embedding_model()
    embeddings = model.encode(text_list, convert_to_numpy=True)
    return embeddings.astype(np.float32)

def embed_query(query):
    model = get_embedding_model()
    vec = model.encode([query], convert_to_numpy=True)[0]
    return vec.astype(np.float32)
