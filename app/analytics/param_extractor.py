"""
Analytics Parameter Extractor.
Uses the LLM to translate natural language queries into executable function parameters.
"""
import json
import re
from datetime import datetime
import structlog
from app.llm.groq_client import get_llm_client
from app.llm.prompts import ANALYTICS_PARAM_EXTRACTION_PROMPT

log = structlog.get_logger(__name__)


async def extract_analytics_params(query: str) -> dict:
    """
    Calls LLM with query and returns a dictionary of extracted parameters.
    """
    today_str = datetime.utcnow().strftime("%Y-%m-%d")
    system_prompt = ANALYTICS_PARAM_EXTRACTION_PROMPT.format(today=today_str)

    messages = [
        {"role": "user", "content": f"Query: {query}"}
    ]

    llm = get_llm_client()
    try:
        reply = await llm.chat(
            system_prompt=system_prompt,
            messages=messages,
            temperature=0.0,  # deterministic output required for JSON
        )

        # Extract JSON using regular expressions to strip any LLM formatting/text
        json_match = re.search(r"\{.*\}", reply, re.DOTALL)
        if json_match:
            json_str = json_match.group(0)
            params = json.loads(json_str)
            log.info("param_extraction_success", params=params)
            return params
        else:
            raise ValueError(f"Could not find JSON structure in LLM reply: {reply}")

    except Exception as exc:
        log.error("param_extraction_failed", error=str(exc))
        # Safest fallback
        return {
            "function_name": "get_revenue",
            "start_date": None,
            "end_date": None,
            "period": "today",
            "extra_params": {}
        }
    
def calculate_date_range_from_period(period: str) -> tuple[str | None, str | None]:
    """
    Helper function to calculate start and end dates based on standard period strings.
    """
    from datetime import timedelta
    today = datetime.utcnow().date()
    
    if period == "today":
        return today.isoformat(), today.isoformat()
    elif period == "yesterday":
        yesterday = today - timedelta(days=1)
        return yesterday.isoformat(), yesterday.isoformat()
    elif period == "this_week":
        start = today - timedelta(days=today.weekday())
        return start.isoformat(), today.isoformat()
    elif period == "last_7_days":
        start = today - timedelta(days=7)
        return start.isoformat(), today.isoformat()
    elif period == "last_30_days":
        start = today - timedelta(days=30)
        return start.isoformat(), today.isoformat()
    elif period == "this_month":
        start = today.replace(day=1)
        return start.isoformat(), today.isoformat()
    elif period == "last_month":
        last_month_end = today.replace(day=1) - timedelta(days=1)
        last_month_start = last_month_end.replace(day=1)
        return last_month_start.isoformat(), last_month_end.isoformat()
    
    return None, None
