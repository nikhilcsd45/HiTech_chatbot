"""
Intent Classifier.
Determines if query belongs to GENERIC (greetings), ANALYTICS (data query), or KNOWLEDGE_BASE (how-to).
"""
import structlog
from app.db.models import IntentType
from app.llm.groq_client import get_llm_client
from app.llm.prompts import CLASSIFIER_SYSTEM_PROMPT

log = structlog.get_logger(__name__)


async def classify_query_intent(query: str) -> IntentType:
    """
    Classifies raw user query into one of three enum values.
    """
    messages = [
        {"role": "user", "content": f"Query: {query}"}
    ]

    llm = get_llm_client()
    try:
        reply = await llm.chat(
            system_prompt=CLASSIFIER_SYSTEM_PROMPT,
            messages=messages,
            temperature=0.0,  # deterministic classification
            max_tokens=10,
        )

        cleaned_reply = reply.strip().upper()
        log.info("query_classified", query=query, raw_intent=cleaned_reply)

        if "ANALYTICS" in cleaned_reply:
            return IntentType.ANALYTICS
        elif "KNOWLEDGE" in cleaned_reply or "KB" in cleaned_reply or "BASE" in cleaned_reply:
            return IntentType.KNOWLEDGE_BASE
        else:
            return IntentType.GENERIC

    except Exception as exc:
        log.error("intent_classification_failed", error=str(exc))
        # Safest fallback is GENERIC path
        return IntentType.GENERIC
