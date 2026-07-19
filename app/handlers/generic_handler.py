"""
Path 1 Handler: Greetings and Generic Conversational Queries.
"""
import structlog
from app.llm.groq_client import get_llm_client
from app.llm.prompts import GENERIC_SYSTEM_PROMPT
from app.db.models import ChatMessage

log = structlog.get_logger(__name__)


async def handle_generic_query(query: str, history: list[ChatMessage]) -> str:
    """
    Handles friendly conversation and generic system questions.
    Injects context of the current session history for continuous chatting.
    """
    log.info("handling_generic_query", query=query)

    # Convert past history into LLM role format
    messages = []
    for msg in history:
        messages.append({
            "role": "user" if msg.role == "user" else "assistant",
            "content": msg.content
        })

    # Append current query
    messages.append({"role": "user", "content": query})

    llm = get_llm_client()
    try:
        reply = await llm.chat(
            system_prompt=GENERIC_SYSTEM_PROMPT,
            messages=messages,
            temperature=0.7,
        )
        return reply
    except Exception as exc:
        log.error("generic_handler_failed", error=str(exc))
        return "Hello! How can I help you today with Gymelite?"
