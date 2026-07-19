"""
Analytics Function: Member Metrics.
"""
from datetime import datetime
import structlog
from app.db.mongodb import get_db

log = structlog.get_logger(__name__)


async def get_new_members(gym_owner_id: str, start_date: str = None, end_date: str = None, **kwargs) -> dict:
    """Counts members enrolled between start_date and end_date."""
    print(f"\n[ANALYTICS RUN] Calling get_new_members (Bypassed DB) for gym_owner_id={gym_owner_id}, start_date={start_date}, end_date={end_date}\n")
    log.info("executing_get_new_members_bypassed", gym_owner_id=gym_owner_id, start_date=start_date, end_date=end_date)

    count = 14  # mock value

    return {
        "metric": "New Members Enrolled",
        "value": count,
        "start_date": start_date or "All Time",
        "end_date": end_date or "Now",
        "is_mock": True
    }


async def get_total_members(gym_owner_id: str, **kwargs) -> dict:
    """Counts total members currently in the gym database."""
    print(f"\n[ANALYTICS RUN] Calling get_total_members (Bypassed DB) for gym_owner_id={gym_owner_id}\n")
    log.info("executing_get_total_members_bypassed", gym_owner_id=gym_owner_id)

    total, active = 150, 138

    return {
        "metric": "Total Registered Members",
        "total": total,
        "active": active,
        "inactive": total - active,
        "is_mock": True
    }
