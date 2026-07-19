"""
Analytics Function: Subscriptions & Plans.
"""
from datetime import datetime
import structlog
from app.db.mongodb import get_db

log = structlog.get_logger(__name__)


async def get_active_subscriptions(gym_owner_id: str, **kwargs) -> dict:
    """Calculates active subscriptions details."""
    print(f"\n[ANALYTICS RUN] Calling get_active_subscriptions (Bypassed DB) for gym_owner_id={gym_owner_id}\n")
    log.info("executing_get_active_subscriptions_bypassed", gym_owner_id=gym_owner_id)

    count = 112  # mock value

    return {
        "metric": "Active Membership Subscriptions",
        "value": count,
        "is_mock": True
    }


async def get_churn_rate(gym_owner_id: str, **kwargs) -> dict:
    """Calculates churn rate percentage."""
    print(f"\n[ANALYTICS RUN] Calling get_churn_rate (Bypassed DB) for gym_owner_id={gym_owner_id}\n")
    log.info("executing_get_churn_rate_bypassed", gym_owner_id=gym_owner_id)

    rate = 4.2  # mock value

    return {
        "metric": "Monthly Churn Rate",
        "value_percentage": round(rate, 2),
        "is_mock": True
    }
