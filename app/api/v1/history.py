"""
Chat History API Endpoints.
Retrieves previous chats and sessions stored in MongoDB.
"""
import structlog
from fastapi import APIRouter, Depends, HTTPException

from app.db.models import ChatSession
from app.dependencies import get_gym_owner_id
from app.core.session_manager import list_owner_sessions, get_or_create_session
from app.config import get_settings

log = structlog.get_logger(__name__)
settings = get_settings()

router = APIRouter(prefix="/history", tags=["history"])


@router.get("/sessions")
async def list_chat_sessions(
    gym_owner_id: str = Depends(get_gym_owner_id),
):
    """
    Returns a list of all chat sessions for the logged-in gym owner.
    """
    log.info("listing_sessions", gym_owner_id=gym_owner_id)
    return await list_owner_sessions(gym_owner_id, limit=settings.max_history_messages)


@router.get("/sessions/{session_id}", response_model=ChatSession)
async def get_session_details(
    session_id: str,
    gym_owner_id: str = Depends(get_gym_owner_id),
):
    """
    Returns the complete message log of a specific session.
    """
    log.info("fetching_session_details", gym_owner_id=gym_owner_id, session_id=session_id)
    session = await get_or_create_session(gym_owner_id, session_id)
    
    # Check ownership
    if session.gym_owner_id != gym_owner_id:
        raise HTTPException(
            status_code=403,
            detail="Forbidden: You do not own this session."
        )
    return session
