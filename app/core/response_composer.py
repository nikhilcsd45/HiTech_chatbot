"""
Response Composer.
Packs outputs uniformly into a standard API ChatResponse schema.
"""
from datetime import datetime
from typing import Any
from app.db.models import ChatResponse, IntentType


def compose_chat_response(
    session_id: str,
    gym_owner_id: str,
    intent: IntentType,
    reply_text: str,
    metadata: dict[str, Any] = None
) -> ChatResponse:
    """
    Standardises ChatResponse outputs.
    """
    if metadata is None:
        metadata = {}

    return ChatResponse(
        session_id=session_id,
        gym_owner_id=gym_owner_id,
        intent=intent,
        response=reply_text,
        timestamp=datetime.utcnow(),
        metadata=metadata
    )
