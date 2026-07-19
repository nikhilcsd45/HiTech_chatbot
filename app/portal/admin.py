"""
FastAPI router for serving the Admin Portal and API endpoints for Knowledge Base CRUD.
"""
from datetime import datetime
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pymongo import ReturnDocument

from app.db.mongodb import get_db
from app.db.models import KBEntryCreate, KBEntryUpdate, KBStatus
from app.pipeline.orchestrator import run_kb_pipeline, process_pdf_task

router = APIRouter(prefix="/admin", tags=["admin"])

# Set up templates folder (app/portal/templates)
templates = Jinja2Templates(directory="app/portal/templates")


# ── Page Route ───────────────────────────────────────────────────────────────

@router.get("/", response_class=HTMLResponse)
async def get_admin_portal(request: Request):
    """
    Renders the HTML Admin Portal.
    """
    return templates.TemplateResponse("admin.html", {"request": request})


@router.get("/chat-ui", response_class=HTMLResponse)
async def get_chat_ui(request: Request):
    """
    Renders the HTML Chat Interface.
    """
    return templates.TemplateResponse("chat_ui.html", {"request": request})


# ── KB API CRUD Endpoints ───────────────────────────────────────────────────

@router.get("/kb")
async def list_kb_entries(category: str = None, status: str = None):
    """
    Fetch all Q&A raw records from MongoDB.
    """
    db = get_db()
    query = {}
    if category:
        query["category"] = category
    if status:
        query["status"] = status

    cursor = db.knowledge_base_raw.find(query).sort("updated_at", -1)
    results = await cursor.to_list(length=1000)

    # Convert ObjectId to string for JSON serialization
    serialized = []
    for doc in results:
        doc["id"] = str(doc.pop("_id"))
        serialized.append(doc)
    return serialized


@router.post("/kb")
async def create_kb_entry(entry: KBEntryCreate):
    """
    Add a new Q&A entry. Automatically flags it as 'dirty' so the pipeline embeds it.
    """
    db = get_db()
    doc = entry.model_dump()
    doc["status"] = KBStatus.DIRTY.value
    doc["created_at"] = datetime.utcnow()
    doc["updated_at"] = datetime.utcnow()

    res = await db.knowledge_base_raw.insert_one(doc)
    return {"message": "KB Entry created successfully. Flagged as dirty.", "id": str(res.inserted_id)}


@router.put("/kb/{entry_id}")
async def update_kb_entry(entry_id: str, entry: KBEntryUpdate):
    """
    Modify an existing Q&A entry. Marks status back to 'dirty'.
    """
    db = get_db()
    if not ObjectId.is_valid(entry_id):
        raise HTTPException(status_code=400, detail="Invalid Entry ID format")

    update_data = {k: v for k, v in entry.model_dump().items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided for update")

    # Mark as dirty since content changed
    update_data["status"] = KBStatus.DIRTY.value
    update_data["updated_at"] = datetime.utcnow()

    res = await db.knowledge_base_raw.find_one_and_update(
        {"_id": ObjectId(entry_id)},
        {"$set": update_data},
        return_document=ReturnDocument.AFTER
    )

    if not res:
        raise HTTPException(status_code=404, detail="Entry not found")

    return {"message": "KB Entry updated successfully. Marked as dirty.", "id": entry_id}


@router.delete("/kb/{entry_id}")
async def delete_kb_entry(entry_id: str):
    """
    Deletes Q&A record. The background pipeline will clean up the orphaned vector later.
    """
    db = get_db()
    if not ObjectId.is_valid(entry_id):
        raise HTTPException(status_code=400, detail="Invalid Entry ID format")

    res = await db.knowledge_base_raw.delete_one({"_id": ObjectId(entry_id)})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Entry not found")

    # Optional: clean vector synchronously or let pipeline handle it
    await db.knowledge_base_vectors.delete_one({"source_id": ObjectId(entry_id)})

    return {"message": "KB Entry and its vector deleted successfully."}


# ── Pipeline Stats & Control ────────────────────────────────────────────────

@router.get("/stats")
async def get_kb_stats():
    """
    Gives aggregate stats (dirty, indexing, indexed count) of the KB.
    """
    db = get_db()
    total_raw = await db.knowledge_base_raw.count_documents({})
    dirty_count = await db.knowledge_base_raw.count_documents({"status": KBStatus.DIRTY.value})
    processing_count = await db.knowledge_base_raw.count_documents({"status": KBStatus.PROCESSING.value})
    indexed_count = await db.knowledge_base_raw.count_documents({"status": KBStatus.INDEXED.value})
    total_vectors = await db.knowledge_base_vectors.count_documents({})

    return {
        "total_kb_records": total_raw,
        "dirty_count": dirty_count,
        "processing_count": processing_count,
        "indexed_count": indexed_count,
        "total_vectors": total_vectors
    }


@router.post("/pipeline/trigger")
async def trigger_pipeline(full_reindex: bool = False):
    """
    Trigger pipeline running in Celery background.
    """
    # Trigger Celery task asynchronously
    task = run_kb_pipeline.delay(full_reindex=full_reindex)
    return {
        "message": "KB pipeline task dispatched.",
        "task_id": task.id,
        "status": "dispatched"
    }


@router.get("/pipeline/status/{task_id}")
async def get_pipeline_task_status(task_id: str):
    """
    Checks the status of the Celery pipeline run.
    """
    # Import celery result wrapper
    from celery.result import AsyncResult
    res = AsyncResult(task_id)
    
    response = {
        "task_id": task_id,
        "status": res.status,
        "result": None
    }
    
    if res.ready():
        response["result"] = res.result
        
    return response


@router.post("/seed")
async def seed_kb():
    """
    Helper endpoint to seed initial data from raw_documentation.py.
    """
    from app.resources.seed_data import SEED_KNOWLEDGE_BASE
    db = get_db()

    # Clear current DB to avoid duplicates if user clicks seed
    await db.knowledge_base_raw.delete_many({})
    await db.knowledge_base_vectors.delete_many({})

    inserted_count = 0
    docs = []
    for item in SEED_KNOWLEDGE_BASE:
        doc = {
            "question": item["question"],
            "answer": item["answer"],
            "category": item["category"],
            "tags": item["tags"],
            "status": KBStatus.DIRTY.value,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        docs.append(doc)

    if docs:
        res = await db.knowledge_base_raw.insert_many(docs)
        inserted_count = len(res.inserted_ids)

    return {
        "message": f"Successfully seeded {inserted_count} records into knowledge_base_raw. All are marked 'dirty'. Please trigger the pipeline to generate embeddings.",
        "count": inserted_count
    }


@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...), force_ai: bool = False):
    """
    Endpoint to receive an uploaded PDF file, save it temporarily,
    and trigger the Celery background processing task.
    """
    import os
    import uuid
    import aiofiles
    
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    # Ensure temporary directory exists inside workspace
    temp_dir = "temp"
    if not os.path.exists(temp_dir):
        os.makedirs(temp_dir)
        
    # Generate unique filename to avoid collision
    temp_filename = f"{uuid.uuid4()}_{file.filename}"
    temp_filepath = os.path.join(temp_dir, temp_filename)
    
    # Save file asynchronously
    try:
        async with aiofiles.open(temp_filepath, "wb") as out_file:
            content = await file.read()
            await out_file.write(content)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {exc}")
        
    # Trigger background Celery task
    try:
        # Convert path to absolute path to ensure Celery worker resolves it correctly
        abs_filepath = os.path.abspath(temp_filepath)
        task = process_pdf_task.delay(abs_filepath, force_ai=force_ai)
        return {
            "message": "PDF uploaded and processing started in background.",
            "task_id": task.id,
            "status": "dispatched"
        }
    except Exception as exc:
        # Clean up file on task dispatch failure
        if os.path.exists(temp_filepath):
            os.remove(temp_filepath)
        raise HTTPException(status_code=500, detail=f"Failed to dispatch processing task: {exc}")

