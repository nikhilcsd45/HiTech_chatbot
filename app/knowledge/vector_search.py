"""
In-memory Cosine Similarity search over MongoDB vectors.
Since MongoDB is self-hosted locally, we fetch vectors and rank them in Python using numpy.
Extremely fast for thousands of rows (< 3ms).
"""
import numpy as np
import structlog
from app.db.mongodb import get_db
from app.knowledge.embedder import generate_embedding
from app.config import get_settings

log = structlog.get_logger(__name__)
settings = get_settings()


async def search_vector_store(query: str, top_k: int = None) -> list[dict]:
    """
    1. Generates embedding for the query.
    2. Fetches all indexed vectors from the database.
    3. Calculates cosine similarity in Python using numpy.
    4. Returns top_k most similar Q&A document matches.
    """
    if top_k is None:
        top_k = settings.vector_search_top_k

    # 1. Embed query
    query_vector = generate_embedding(query)
    query_norm = np.linalg.norm(query_vector)
    if query_norm == 0:
        return []

    # 2. Fetch all vectors from MongoDB
    db = get_db()
    cursor = db.knowledge_base_vectors.find(
        {},
        {"source_id": 1, "question": 1, "answer": 1, "category": 1, "embedding": 1}
    )
    docs = await cursor.to_list(length=10000)

    if not docs:
        log.warning("vector_search_empty_store")
        return []

    # 3. Compute cosine similarity in vectorised numpy
    doc_vectors = np.array([doc["embedding"] for doc in docs])
    query_vector_np = np.array(query_vector)

    # Dot product of query with all docs
    dot_products = np.dot(doc_vectors, query_vector_np)

    # Norms of all docs
    doc_norms = np.linalg.norm(doc_vectors, axis=1)

    # Prevent division by zero
    doc_norms[doc_norms == 0] = 1e-10

    # Cosine similarities
    similarities = dot_products / (doc_norms * query_norm)

    # Sort in descending order
    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []
    for idx in top_indices:
        similarity_score = float(similarities[idx])
        doc = docs[idx]
        results.append({
            "source_id": str(doc["source_id"]),
            "question": doc["question"],
            "answer": doc["answer"],
            "category": doc["category"],
            "score": similarity_score
        })

    log.info("vector_search_completed", results_count=len(results), top_score=results[0]["score"] if results else 0)
    return results
