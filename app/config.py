"""
Gymelite Chatbot Microservice — Application Settings
All configuration is driven by environment variables (or .env file).
Change LLM_PROVIDER / LLM_MODEL to swap the LLM without touching code.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── Application ────────────────────────────────────────────────────
    app_name: str = "Gymelite Chatbot Service"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    app_debug: bool = True
    log_level: str = "INFO"

    # ── MongoDB ─────────────────────────────────────────────────────────
    mongodb_uri: str = "mongodb://localhost:27017"
    mongodb_db_name: str = "gymelite_chatbot"

    # ── LLM (configurable provider) ─────────────────────────────────────
    llm_provider: str = "groq"
    llm_model: str = "llama-3.3-70b-versatile"
    llm_api_key: str = ""
    llm_base_url: str = "https://api.groq.com/openai/v1"
    llm_timeout_seconds: int = 15
    llm_max_retries: int = 3

    # ── Node.js Gateway Security ────────────────────────────────────────
    ai_service_api_key: str = "gym_elite_ai_key_xyz123"
    ai_service_api_secret: str = "gym_elite_ai_secret_abc789"

    # ── Embedding ───────────────────────────────────────────────────────
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    embedding_dimension: int = 384

    # ── JWT (decoded from Gymelite main system) ─────────────────────────
    jwt_secret_key: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"

    # ── Redis / Celery ──────────────────────────────────────────────────
    redis_url: str = "redis://localhost:6379/0"
    celery_broker_url: str = "redis://localhost:6379/0"
    celery_result_backend: str = "redis://localhost:6379/1"

    # ── Rate Limiting ───────────────────────────────────────────────────
    rate_limit_per_minute: int = 30

    # ── Chat History ────────────────────────────────────────────────────
    max_history_messages: int = 20
    context_window_messages: int = 10

    # ── Vector Search ───────────────────────────────────────────────────
    vector_search_top_k: int = 5


@lru_cache()
def get_settings() -> Settings:
    """Cached singleton — call this anywhere to get settings."""
    return Settings()
