"""
Local embedding generator using sentence-transformers.
Model is loaded as a singleton to save memory and startup time.
"""
from sentence_transformers import SentenceTransformer
import structlog
from app.config import get_settings

log = structlog.get_logger(__name__)
settings = get_settings()

_model: SentenceTransformer | None = None


def get_embedding_model() -> SentenceTransformer:
    """Return the loaded SentenceTransformer model instance (singleton)."""
    global _model
    if _model is None:
        model_name = settings.embedding_model
        log.info("loading_embedding_model", model=model_name)
        # SentenceTransformer loads from local cache or downloads on demand
        _model = SentenceTransformer(model_name)
        log.info("embedding_model_loaded")
    return _model


def generate_embedding(text: str) -> list[float]:
    """
    Generate an embedding vector for a single string.
    Returns: List of floats representing the dense vector.
    """
    model = get_embedding_model()
    # encode returns a numpy array, convert to list of floats for JSON/Mongo storage
    embedding = model.encode(text, convert_to_numpy=True)
    return embedding.tolist()


def generate_embeddings_batch(texts: list[str]) -> list[list[float]]:
    """
    Generate embedding vectors for a list of strings in batch.
    """
    if not texts:
        return []
    model = get_embedding_model()
    embeddings = model.encode(texts, convert_to_numpy=True)
    return [vec.tolist() for vec in embeddings]
