"""
Data Pipeline Orchestrator.
Coordinates loader, cleaner, embedder, and ingester inside Celery background tasks.
"""
from celery.utils.log import get_task_logger
from app.pipeline.celery_app import celery_app
from app.pipeline.loader import load_dirty_records, get_sync_db
from app.pipeline.cleaner import clean_kb_records
from app.pipeline.embedder import generate_vectors_for_records
from app.pipeline.ingester import ingest_vectors_to_db, clean_orphaned_vectors

log = get_task_logger(__name__)


@celery_app.task(bind=True, name="app.pipeline.run_kb_pipeline")
def run_kb_pipeline(self, full_reindex: bool = False) -> dict:
    """
    Background worker task to clean, embed, and ingest Q&A changes.
    """
    log.info(f"Starting KB Pipeline Task. ID: {self.request.id}, full_reindex={full_reindex}")
    db = get_sync_db()

    try:
        # 1. Load records flagged as dirty (or all if full reindex)
        dirty_records = load_dirty_records(full_reindex=full_reindex)
        if not dirty_records:
            log.info("No modified records found. Pipeline execution skipped.")
            # Clean orphaned vectors anyway
            orphans_removed = clean_orphaned_vectors()
            return {
                "status": "success",
                "processed_count": 0,
                "orphans_removed": orphans_removed,
                "message": "No new records to process."
            }

        # 2. Sanitise and normalise text content
        cleaned_records = clean_kb_records(dirty_records)

        # 3. Generate embeddings using HuggingFace sentence-transformers
        vectors = generate_vectors_for_records(cleaned_records)

        # 4. Ingest and upsert into the vectors collection
        ingested_count = ingest_vectors_to_db(vectors)

        # 5. Clean up deleted records
        orphans_removed = clean_orphaned_vectors()

        log.info(f"KB Pipeline completed successfully. Ingested: {ingested_count}, Orphans Removed: {orphans_removed}")
        return {
            "status": "success",
            "processed_count": ingested_count,
            "orphans_removed": orphans_removed,
            "message": f"Successfully processed {ingested_count} records."
        }

    except Exception as exc:
        log.error(f"KB Pipeline task failed: {exc}", exc_info=True)
        # Release the locked records back to 'dirty' state so they can be retried later
        if 'dirty_records' in locals() and dirty_records:
            record_ids = [rec["_id"] for rec in dirty_records]
            db.knowledge_base_raw.update_many(
                {"_id": {"$in": record_ids}, "status": "processing"},
                {"$set": {"status": "dirty"}}
            )
        raise exc


@celery_app.task(bind=True, name="app.pipeline.process_pdf_task")
def process_pdf_task(self, pdf_path: str, force_ai: bool = False) -> dict:
    """
    Background worker task to parse a PDF file, format it into Q&A entries,
    and trigger the vectorization pipeline.
    """
    log.info(f"Starting PDF Processing Task. ID: {self.request.id}, path={pdf_path}")
    
    import os
    from app.pipeline.pdf_parser import parse_pdf_to_qa
    from app.db.models import KBStatus
    from datetime import datetime
    
    db = get_sync_db()
    
    try:
        # 1. Parse the PDF into Q&A entries
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"Uploaded PDF not found at: {pdf_path}")
            
        entries = parse_pdf_to_qa(pdf_path, force_ai=force_ai)
        if not entries:
            log.warning("No Q&A entries extracted from PDF.")
            # Clean up the file
            if os.path.exists(pdf_path):
                os.remove(pdf_path)
            return {
                "status": "success",
                "processed_count": 0,
                "message": "No Q&A pairs could be extracted from this PDF."
            }
            
        # 2. Insert extracted entries into the raw collection as 'dirty'
        inserted_docs = []
        for entry in entries:
            doc = {
                "question": entry["question"],
                "answer": entry["answer"],
                "category": entry.get("category", "general"),
                "tags": entry.get("tags", []),
                "status": KBStatus.DIRTY.value,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
            inserted_docs.append(doc)
            
        res = db.knowledge_base_raw.insert_many(inserted_docs)
        inserted_count = len(res.inserted_ids)
        log.info(f"Successfully inserted {inserted_count} raw records from PDF.")
        
        # 3. Synchronously run the KB pipeline to embed and index these new dirty records
        # Since we are already in a worker process, we can call the orchestrator's pipeline function directly
        pipeline_res = run_kb_pipeline(full_reindex=False)
        
        # 4. Clean up the temporary PDF file
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
            
        return {
            "status": "success",
            "processed_count": inserted_count,
            "pipeline_result": pipeline_res,
            "message": f"Successfully processed PDF: extracted and vectorized {inserted_count} entries."
        }
        
    except Exception as exc:
        log.error(f"PDF Processing Task failed: {exc}", exc_info=True)
        # Clean up file in case of failure
        if os.path.exists(pdf_path):
            try:
                os.remove(pdf_path)
            except Exception:
                pass
        raise exc

