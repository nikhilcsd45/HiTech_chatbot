"""
Data Pipeline: Loader.
Connects to MongoDB synchronously (using pymongo) and loads records for indexing.
"""
from pymongo import MongoClient
import structlog
from app.config import get_settings

log = structlog.get_logger(__name__)
settings = get_settings()


def get_sync_db():
    """Return a synchronous MongoClient db instance for Celery tasks."""
    client = MongoClient(settings.mongodb_uri)
    return client[settings.mongodb_db_name]


def load_dirty_records(full_reindex: bool = False) -> list[dict]:
    """
    Fetches records to process.
    - If full_reindex is True: Fetches all records.
    - If full_reindex is False: Fetches only status="dirty" records.
    
    Locks fetched records by marking status="processing".
    """
    db = get_sync_db()

    query = {} if full_reindex else {"status": "dirty"}

    log.info("loading_records", full_reindex=full_reindex)
    records = list(db.knowledge_base_raw.find(query))

    if not records:
        log.info("no_records_to_process")
        return []

    # Update status to "processing" in bulk to prevent race conditions
    record_ids = [rec["_id"] for rec in records]
    db.knowledge_base_raw.update_many(
        {"_id": {"$in": record_ids}},
        {"$set": {"status": "processing"}}
    )

    log.info("loaded_records_locked", count=len(records))
    return records
