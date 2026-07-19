"""
Celery configuration for the Gymelite background pipeline.
"""
from celery import Celery
from app.config import get_settings

settings = get_settings()

celery_app = Celery(
    "gymelite_pipeline",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=[
        "app.pipeline.orchestrator",
    ]
)

# ── Celery Configurations ───────────────────────────────────────────────────
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Kolkata",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=300, # hard limit 5 mins per task
)
