"""
Pipeline API router.
Enables programmatic triggering of vector indexing.
"""
import structlog
from fastapi import APIRouter, HTTPException

from app.db.models import PipelineTriggerRequest, PipelineRunResult, PipelineStatus
from app.pipeline.orchestrator import run_kb_pipeline

log = structlog.get_logger(__name__)

router = APIRouter(prefix="/pipeline", tags=["pipeline"])


@router.post("/trigger", response_model=PipelineRunResult)
async def trigger_kb_pipeline(request: PipelineTriggerRequest):
    """
    Manually triggers the background task to clean, embed, and ingest dirty raw records.
    """
    log.info("pipeline_triggered_via_api", full_reindex=request.full_reindex)
    try:
        task = run_kb_pipeline.delay(full_reindex=request.full_reindex)
        return PipelineRunResult(
            status=PipelineStatus.RUNNING,
            task_id=task.id,
            message="Clean-up and indexing background worker started successfully."
        )
    except Exception as exc:
        log.error("pipeline_dispatch_failed", error=str(exc))
        return PipelineRunResult(
            status=PipelineStatus.FAILED,
            message=f"Pipeline trigger failed: {exc}"
        )


@router.get("/status/{task_id}", response_model=PipelineRunResult)
async def get_pipeline_status(task_id: str):
    """
    Check the status and statistics of a dispatched pipeline task.
    """
    from celery.result import AsyncResult
    res = AsyncResult(task_id)
    
    status_map = {
        "PENDING": PipelineStatus.IDLE,
        "STARTED": PipelineStatus.RUNNING,
        "SUCCESS": PipelineStatus.DONE,
        "FAILURE": PipelineStatus.FAILED,
    }
    
    current_status = status_map.get(res.status, PipelineStatus.RUNNING)
    processed_count = 0
    message = f"Task is currently in state: {res.status}"

    if res.ready():
        if res.status == "SUCCESS":
            processed_count = res.result.get("processed_count", 0)
            message = res.result.get("message", "Task finished successfully.")
        else:
            message = f"Task failed: {res.result}"

    return PipelineRunResult(
        status=current_status,
        task_id=task_id,
        records_processed=processed_count,
        message=message
    )
