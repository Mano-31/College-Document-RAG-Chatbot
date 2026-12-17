import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

@__import__("functools").lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer(MODEL_NAME)

def build_index(chunks: list[dict]):
    if not chunks:
        raise ValueError("Cannot build an index from an empty chunk list.")
    model = get_embedding_model()
    vectors = model.encode(
        [item["text"] for item in chunks],
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    ).astype("float32")
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return index

def search_index(index, chunks: list[dict], question: str, top_k: int = 4):
    model = get_embedding_model()
    query_vector = model.encode(
        [question], convert_to_numpy=True, normalize_embeddings=True
    ).astype("float32")
    scores, indices = index.search(query_vector, min(top_k, len(chunks)))
    results = []
    for score, idx in zip(scores[0], indices[0]):
        if idx >= 0:
            item = dict(chunks[int(idx)])
            item["score"] = float(score)
            results.append(item)
    return results
