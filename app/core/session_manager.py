"""
Session Manager.
CRUD operations for storing and fetching gym owner chat history in MongoDB.
"""
import uuid
from datetime import datetime
import structlog
from app.db.mongodb import get_db
from app.db.models import ChatSession, ChatMessage, MessageRole, IntentType

log = structlog.get_logger(__name__)


async def get_or_create_session(gym_owner_id: str, session_id: str | None = None) -> ChatSession:
    """
    Retrieves an existing session by ID or creates a new one for the owner.
    """
    db = get_db()

    if not session_id:
        session_id = str(uuid.uuid4())

    doc = await db.chat_sessions.find_one({"session_id": session_id})

    if doc:
        # Check ownership (security sandbox)
        if doc["gym_owner_id"] != gym_owner_id:
            log.warning("unauthorised_session_access", gym_owner_id=gym_owner_id, session_id=session_id)
            session_id = str(uuid.uuid4())
            doc = None

    if not doc:
        # Create a new session document
        session_obj = ChatSession(
            gym_owner_id=gym_owner_id,
            session_id=session_id,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            messages=[]
        )
        await db.chat_sessions.insert_one(session_obj.model_dump())
        log.info("chat_session_created", gym_owner_id=gym_owner_id, session_id=session_id)
        return session_obj

    # Convert mongo doc to Pydantic object
    return ChatSession(**doc)


async def append_message_to_session(
    gym_owner_id: str,
    session_id: str,
    role: MessageRole,
    content: str,
    intent: IntentType | None = None
) -> ChatMessage:
    """
    Appends a user or assistant message to the chat history.
    Updates the session's 'updated_at' timestamp.
    """
    db = get_db()
    msg = ChatMessage(
        role=role,
        content=content,
        intent=intent,
        timestamp=datetime.utcnow()
    )

    await db.chat_sessions.update_one(
        {"session_id": session_id, "gym_owner_id": gym_owner_id},
        {
            "$push": {"messages": msg.model_dump()},
            "$set": {"updated_at": datetime.utcnow()}
        }
    )

    log.debug("message_appended", session_id=session_id, role=role, intent=intent)
    return msg


async def get_session_history(
    gym_owner_id: str,
    session_id: str,
    limit: int = 20
) -> list[ChatMessage]:
    """
    Returns the last N messages of a session for conversational context.
    """
    session = await get_or_create_session(gym_owner_id, session_id)
    # Sort or slice to get the latest messages
    return session.messages[-limit:]


async def list_owner_sessions(gym_owner_id: str, limit: int = 50) -> list[dict]:
    """
    Lists metadata of all sessions belonging to a specific gym owner.
    Does not fetch full messages to keep payloads lightweight.
    """
    db = get_db()
    cursor = db.chat_sessions.find(
        {"gym_owner_id": gym_owner_id},
        {"session_id": 1, "created_at": 1, "updated_at": 1}
    ).sort("updated_at", -1).limit(limit)

    results = await cursor.to_list(length=limit)
    return [
        {
            "session_id": doc["session_id"],
            "created_at": doc["created_at"],
            "updated_at": doc["updated_at"]
        }
        for doc in results
    ]
