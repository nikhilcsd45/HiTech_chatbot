"""
Path 2 Handler: Analytics Queries.
Extracts parameters, executes registered analytics logic, and refines numeric results into a conversational narrative.
"""
import structlog
from app.analytics.param_extractor import extract_analytics_params, calculate_date_range_from_period
from app.analytics.registry import get_registered_function
from app.llm.groq_client import get_llm_client
from app.llm.prompts import ANALYTICS_NARRATIVE_SYSTEM_PROMPT
from app.db.models import ChatMessage

log = structlog.get_logger(__name__)


async def handle_analytics_query(query: str, gym_owner_id: str, history: list[ChatMessage]) -> str:
    """
    1. Extracts function name and dates from natural query.
    2. Runs registered DB aggregation metrics function.
    3. Feeds raw results to Groq to generate a user-friendly conversational response.
    """
    log.info("handling_analytics_query", query=query, gym_owner_id=gym_owner_id)

    # 1. Parse query parameters using LLM
    params = await extract_analytics_params(query)
    func_name = params.get("function_name")
    
    start_date = params.get("start_date")
    end_date = params.get("end_date")
    period = params.get("period")
    extra_params = params.get("extra_params") or {}

    # If period is supplied but dates are missing, resolve dates dynamically
    if period and not (start_date or end_date):
        calc_start, calc_end = calculate_date_range_from_period(period)
        start_date = start_date or calc_start
        end_date = end_date or calc_end

    # 2. Retrieve and run the registered function
    func = get_registered_function(func_name)
    if not func:
        log.warning("unregistered_analytics_function", func_name=func_name)
        # Fallback to get_revenue if not resolved
        func = get_registered_function("get_revenue")
        func_name = "get_revenue"

    try:
        raw_result = await func(
            gym_owner_id=gym_owner_id,
            start_date=start_date,
            end_date=end_date,
            **extra_params
        )
    except Exception as exc:
        log.error("analytics_execution_failed", function=func_name, error=str(exc))
        return "I'm sorry, I encountered an error while pulling the analytics data from the database. Please try again."

    # 3. Refine numeric results into a conversational narrative using LLM
    prompt_messages = [
        {"role": "user", "content": f"User query: {query}\n\nRetrieved DB Data:\n{raw_result}"}
    ]

    llm = get_llm_client()
    try:
        conversational_response = await llm.chat(
            system_prompt=ANALYTICS_NARRATIVE_SYSTEM_PROMPT,
            messages=prompt_messages,
            temperature=0.3, # low temperature for numerical accuracy representation
        )
        return conversational_response
    except Exception as exc:
        log.error("analytics_refinement_failed", error=str(exc))
        # Direct fallback formatting if LLM fails
        return f"Here is the data I found: {raw_result.get('metric')}: {raw_result.get('value') or raw_result.get('total')}"


async def stream_analytics_query(query: str, gym_owner_id: str, history: list[ChatMessage]):
    """
    Handles streaming analytics query refinement.
    """
    log.info("streaming_analytics_query", query=query, gym_owner_id=gym_owner_id)

    # 1. Parse query parameters using LLM
    params = await extract_analytics_params(query)
    func_name = params.get("function_name")
    
    start_date = params.get("start_date")
    end_date = params.get("end_date")
    period = params.get("period")
    extra_params = params.get("extra_params") or {}

    # If period is supplied but dates are missing, resolve dates dynamically
    if period and not (start_date or end_date):
        calc_start, calc_end = calculate_date_range_from_period(period)
        start_date = start_date or calc_start
        end_date = end_date or calc_end

    # 2. Retrieve and run the registered function
    func = get_registered_function(func_name)
    if not func:
        log.warning("unregistered_analytics_function", func_name=func_name)
        # Fallback to get_revenue if not resolved
        func = get_registered_function("get_revenue")
        func_name = "get_revenue"

    try:
        raw_result = await func(
            gym_owner_id=gym_owner_id,
            start_date=start_date,
            end_date=end_date,
            **extra_params
        )
    except Exception as exc:
        log.error("analytics_execution_failed", function=func_name, error=str(exc))
        yield "I'm sorry, I encountered an error while pulling the analytics data from the database. Please try again."
        return

    # 3. Refine numeric results into a conversational narrative using LLM
    prompt_messages = [
        {"role": "user", "content": f"User query: {query}\n\nRetrieved DB Data:\n{raw_result}"}
    ]

    llm = get_llm_client()
    try:
        async for chunk in llm.stream_chat(
            system_prompt=ANALYTICS_NARRATIVE_SYSTEM_PROMPT,
            messages=prompt_messages,
            temperature=0.3,
        ):
            yield chunk
    except Exception as exc:
        log.error("analytics_stream_refinement_failed", error=str(exc))
        yield f"Here is the data I found: {raw_result.get('metric')}: {raw_result.get('value') or raw_result.get('total')}"
