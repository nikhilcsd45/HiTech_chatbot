"""
Data Pipeline: Ingester.
Saves vector records back to MongoDB Atlas/local collections and marks raw records as indexed.
"""
from datetime import datetime
from pymongo import UpdateOne
import structlog
from app.pipeline.loader import get_sync_db

log = structlog.get_logger(__name__)


def ingest_vectors_to_db(records_with_vectors: list[dict]) -> int:
    """
    1. Writes vectors to knowledge_base_vectors collection (upsert by source_id).
    2. Marks raw documents as 'indexed' in knowledge_base_raw.
    Returns: Number of successfully ingested records.
    """
    if not records_with_vectors:
        return 0

    db = get_sync_db()
    vector_ops = []
    raw_ids = []

    for rec in records_with_vectors:
        source_id = rec["source_id"]
        raw_ids.append(source_id)

        # Upsert vector representation
        vector_ops.append(
            UpdateOne(
                {"source_id": source_id},
                {
                    "$set": {
                        "source_id": source_id,
                        "question": rec["question"],
                        "answer": rec["answer"],
                        "category": rec["category"],
                        "embedding": rec["embedding"],
                        "indexed_at": datetime.utcnow()
                    }
                },
                upsert=True
            )
        )

    # Executing write operations
    if vector_ops:
        log.info("writing_vectors_to_db", count=len(vector_ops))
        db.knowledge_base_vectors.bulk_write(vector_ops)

        # Update status in the raw collection to indexed
        db.knowledge_base_raw.update_many(
            {"_id": {"$in": raw_ids}},
            {"$set": {"status": "indexed", "updated_at": datetime.utcnow()}}
        )

    log.info("ingestion_completed", count=len(records_with_vectors))
    return len(records_with_vectors)


def clean_orphaned_vectors() -> int:
    """
    Removes vectors from knowledge_base_vectors if their source_id
    no longer exists in knowledge_base_raw.
    """
    db = get_sync_db()
    
    # Simple lookup
    raw_ids = [doc["_id"] for doc in db.knowledge_base_raw.find({}, {"_id": 1})]
    
    delete_result = db.knowledge_base_vectors.delete_many(
        {"source_id": {"$not": {"$in": raw_ids}}}
    )
    
    log.info("orphaned_vectors_cleaned", count=delete_result.deleted_count)
    return delete_result.deleted_count
