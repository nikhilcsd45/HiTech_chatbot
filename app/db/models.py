"""
Pydantic models for MongoDB documents and API contracts.
"""
from __future__ import annotations
from datetime import datetime
from enum import Enum
from typing import Any, Optional
from pydantic import BaseModel, Field
from bson import ObjectId


# ── Enums ────────────────────────────────────────────────────────────────────

class IntentType(str, Enum):
    GENERIC = "generic"
    ANALYTICS = "analytics"
    KNOWLEDGE_BASE = "knowledge_base"


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"


class KBStatus(str, Enum):
    DIRTY = "dirty"          # modified, needs re-embedding
    PROCESSING = "processing"
    INDEXED = "indexed"


class PipelineStatus(str, Enum):
    IDLE = "idle"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"


# ── Helpers ──────────────────────────────────────────────────────────────────

class PyObjectId(str):
    """Serialisable wrapper for MongoDB ObjectIds."""
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if isinstance(v, ObjectId):
            return str(v)
        if ObjectId.is_valid(str(v)):
            return str(v)
        raise ValueError("Invalid ObjectId")


# ── Chat Models ──────────────────────────────────────────────────────────────

class ChatMessage(BaseModel):
    role: MessageRole
    content: str
    intent: Optional[IntentType] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] = Field(default_factory=dict)


class ChatSession(BaseModel):
    gym_owner_id: str
    session_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    messages: list[ChatMessage] = Field(default_factory=list)


# ── API Request / Response ───────────────────────────────────────────────────

class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000)
    session_id: Optional[str] = None   # if None, a new session is created


class ChatResponse(BaseModel):
    session_id: str
    gym_owner_id: str
    intent: IntentType
    response: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] = Field(default_factory=dict)


# ── Knowledge Base Models ────────────────────────────────────────────────────

class KBEntryCreate(BaseModel):
    question: str = Field(..., min_length=5)
    answer: str = Field(..., min_length=10)
    category: str = "general"
    tags: list[str] = Field(default_factory=list)


class KBEntryUpdate(BaseModel):
    question: Optional[str] = None
    answer: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[list[str]] = None


class KBEntryOut(BaseModel):
    id: str
    question: str
    answer: str
    category: str
    tags: list[str]
    status: KBStatus
    created_at: datetime
    updated_at: datetime


# ── Pipeline Models ──────────────────────────────────────────────────────────

class PipelineTriggerRequest(BaseModel):
    full_reindex: bool = False   # if True, re-embed ALL records


class PipelineRunResult(BaseModel):
    status: PipelineStatus
    task_id: Optional[str] = None
    records_processed: int = 0
    message: str = ""
