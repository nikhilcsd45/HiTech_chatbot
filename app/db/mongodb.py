"""
MongoDB async client using Motor.
Provides a single shared database reference used across the app.
"""
import certifi
import motor.motor_asyncio
from app.config import get_settings

settings = get_settings()

# ── Motor async client (one per process) ────────────────────────────────────
_client: motor.motor_asyncio.AsyncIOMotorClient | None = None
_db = None


def get_client() -> motor.motor_asyncio.AsyncIOMotorClient:
    global _client
    if _client is None:
        client_kwargs = {}
        # Auto-configure SSL/TLS CA certificates for MongoDB Atlas / TLS URIs
        if (
            "mongodb+srv://" in settings.mongodb_uri
            or "tls=true" in settings.mongodb_uri.lower()
            or "ssl=true" in settings.mongodb_uri.lower()
        ):
            client_kwargs["tlsCAFile"] = certifi.where()

        _client = motor.motor_asyncio.AsyncIOMotorClient(
            settings.mongodb_uri,
            **client_kwargs
        )
    return _client


def get_db():
    global _db
    if _db is None:
        client = get_client()
        try:
            default_db = client.get_default_database()
            _db = default_db if default_db is not None else client[settings.mongodb_db_name]
        except Exception:
            _db = client[settings.mongodb_db_name]
    return _db


async def create_indexes() -> None:
    """
    Called once on startup to ensure all necessary indexes exist.
    Idempotent — safe to call multiple times.
    """
    db = get_db()

    # chat_sessions: fast lookup by gym_owner_id, sorted by time
    await db.chat_sessions.create_index(
        [("gym_owner_id", 1), ("updated_at", -1)]
    )
    await db.chat_sessions.create_index("session_id", unique=True)

    # knowledge_base_raw: filter dirty records efficiently
    await db.knowledge_base_raw.create_index("status")
    await db.knowledge_base_raw.create_index("category")
    await db.knowledge_base_raw.create_index("updated_at")

    # knowledge_base_vectors: lookup by source_id for upserts
    await db.knowledge_base_vectors.create_index("source_id", unique=True)

    # analytics cache TTL index
    await db.analytics_cache.create_index("expires_at", expireAfterSeconds=0)
    await db.analytics_cache.create_index(
        [("gym_owner_id", 1), ("query_hash", 1)]
    )


async def close_connection() -> None:
    global _client
    if _client:
        _client.close()
        _client = None
