"""
Data Pipeline: Embeddings Generator.
Generates vectors for cleaned records using the configured model.
"""
import structlog
from app.knowledge.embedder import generate_embeddings_batch

log = structlog.get_logger(__name__)


def generate_vectors_for_records(cleaned_records: list[dict]) -> list[dict]:
    """
    Takes cleaned records and batch generates embedding vectors for each question.
    """
    if not cleaned_records:
        return []

    log.info("generating_embeddings_batch", count=len(cleaned_records))

    # We embed the questions since user query matches the questions format.
    questions = [rec["question"] for rec in cleaned_records]

    try:
        embeddings = generate_embeddings_batch(questions)

        # Attach embeddings to records
        for idx, rec in enumerate(cleaned_records):
            rec["embedding"] = embeddings[idx]

        log.info("embeddings_generation_success", count=len(cleaned_records))
        return cleaned_records
    except Exception as exc:
        log.error("embeddings_generation_failed", error=str(exc))
        raise exc
