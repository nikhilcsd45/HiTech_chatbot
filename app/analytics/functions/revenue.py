"""
Analytics Function: Revenue Calculations.
"""
from datetime import datetime
import structlog
from app.db.mongodb import get_db

log = structlog.get_logger(__name__)


async def get_revenue(gym_owner_id: str, start_date: str = None, end_date: str = None, **kwargs) -> dict:
    """
    Calculates total revenue collected from plan sales and gym store transactions.
    """
    print(f"\n[ANALYTICS RUN] Calling get_revenue (Bypassed DB) for gym_owner_id={gym_owner_id}, start_date={start_date}, end_date={end_date}\n")
    log.info("executing_get_revenue_bypassed", gym_owner_id=gym_owner_id, start_date=start_date, end_date=end_date)

    total_collected = 125400.00

    return {
        "metric": "Total Revenue",
        "value": total_collected,
        "currency": "INR",
        "start_date": start_date or "All Time",
        "end_date": end_date or "Now",
        "is_mock": True
    }
