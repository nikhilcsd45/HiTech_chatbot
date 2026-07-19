"""
Function Registry for Gymelite Analytics.
Maps extracted function names to executable Python functions.
"""
from typing import Callable, Coroutine, Any

from app.analytics.functions.revenue import get_revenue
from app.analytics.functions.members import get_new_members, get_total_members
from app.analytics.functions.attendance import get_attendance
from app.analytics.functions.subscriptions import get_active_subscriptions, get_churn_rate

# Type signature for analytics async functions
AnalyticsFunc = Callable[..., Coroutine[Any, Any, dict]]

# ── Function Maps ────────────────────────────────────────────────────────────
FUNCTION_REGISTRY: dict[str, AnalyticsFunc] = {
    "get_revenue": get_revenue,
    "get_new_members": get_new_members,
    "get_total_members": get_total_members,
    "get_attendance": get_attendance,
    "get_active_subscriptions": get_active_subscriptions,
    "get_churn_rate": get_churn_rate,
}


def register_function(name: str, func: AnalyticsFunc) -> None:
    """Register custom analytics function dynamically."""
    FUNCTION_REGISTRY[name] = func


def get_registered_function(name: str) -> AnalyticsFunc | None:
    """Lookup registered function by name."""
    return FUNCTION_REGISTRY.get(name)
