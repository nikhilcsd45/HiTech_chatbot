"""
Analytics Function: Attendance Stats.
"""
from datetime import datetime
import structlog
from app.db.mongodb import get_db

log = structlog.get_logger(__name__)


async def get_attendance(gym_owner_id: str, start_date: str = None, end_date: str = None, **kwargs) -> dict:
    """Calculates attendance count and percentages."""
    print(f"\n[ANALYTICS RUN] Calling get_attendance (Bypassed DB) for gym_owner_id={gym_owner_id}, start_date={start_date}, end_date={end_date}\n")
    log.info("executing_get_attendance_bypassed", gym_owner_id=gym_owner_id, start_date=start_date, end_date=end_date)

    # Bypassed DB fetch: mock values returned directly
    present, absent, rate = 84, 16, 84.0

    return {
        "metric": "Daily Attendance Summary",
        "total_records": present + absent,
        "present": present,
        "absent": absent,
        "attendance_rate_percentage": round(rate, 2),
        "is_mock": True
    }
