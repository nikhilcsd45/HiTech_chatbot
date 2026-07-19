"""
Main entry point for the Gymelite Chatbot Microservice FastAPI app.
Mounts all sub-routers, sets up lifespan hooks, handles CORS, and exposes health checks.
"""
from contextlib import asynccontextmanager
import structlog
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.config import get_settings
from app.db.mongodb import create_indexes, close_connection
from app.api.v1.chat import router as chat_router
from app.api.v1.history import router as history_router
from app.api.v1.pipeline import router as pipeline_router
from app.portal.admin import router as admin_router

settings = get_settings()

# Setup structured logging
structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ]
)
log = structlog.get_logger()

# ── Lifespan Context Manager ──────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Handles startup database connection, index creations,
    and shutdown cleanup.
    """
    log.info("application_starting", environment=settings.app_env)
    # Ensure MongoDB indexes exist and preload embedding model
    try:
        await create_indexes()
        log.info("mongodb_indexes_created")
    except Exception as exc:
        log.error("mongodb_index_creation_failed", error=str(exc))
        
    try:
        from app.knowledge.embedder import get_embedding_model
        get_embedding_model()
        log.info("embedding_model_preloaded")
    except Exception as exc:
        log.error("embedding_model_preload_failed", error=str(exc))
        
    yield
    
    # Clean up connections
    await close_connection()
    log.info("application_stopped")


# ── Limiter for Rate Throttling ───────────────────────────────────────────────

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[f"{settings.rate_limit_per_minute}/minute"]
)


# ── Create FastAPI Instance ───────────────────────────────────────────────────

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    debug=settings.app_debug,
    lifespan=lifespan,
)

# Attach slowapi rate limiter instance
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)


# ── Middleware ────────────────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Global Error Handling Middleware ──────────────────────────────────────────

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    log.error("global_exception_occurred", path=request.url.path, error=str(exc))
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "An internal server error occurred. Please try again."}
    )


# ── Routes & Mounts ───────────────────────────────────────────────────────────

@app.get("/", tags=["system"])
async def root():
    """Root endpoint returning backend status."""
    return {"message": "backend server is running"}


# Health check
@app.get("/api/v1/health", tags=["system"])
async def health_check():
    """System health check endpoint."""
    return {
        "status": "healthy",
        "service": settings.app_name,
        "database": "connected"
    }

# Main chat API
app.include_router(chat_router, prefix="/api/v1")
app.include_router(history_router, prefix="/api/v1")
app.include_router(pipeline_router, prefix="/api/v1")

# Admin Portal HTML pages
app.include_router(admin_router)


@app.post("/api/chat")
async def gateway_chat(request: Request):
    """
    Gateway endpoint for Node.js backend.
    Handles tool checking (if tools are passed) and streaming text responses (if tools are not passed).
    """
    # Check authorization headers
    req_api_key = request.headers.get("x-api-key")
    req_api_secret = request.headers.get("x-api-secret")
    if req_api_key != settings.ai_service_api_key or req_api_secret != settings.ai_service_api_secret:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"message": "Unauthorized: Invalid API Key or Secret"}
        )

    import httpx

    try:
        body = await request.json()
    except Exception:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": "Invalid JSON body"}
        )
        
    messages = body.get("messages", [])
    tools = body.get("tools", [])
    
    # Load Groq settings
    model = settings.llm_model
    api_key = settings.llm_api_key
    base_url = settings.llm_base_url.rstrip("/")
    timeout = settings.llm_timeout_seconds
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # If tools is provided, we do a non-streaming tool evaluation call
    if tools:
        payload = {
            "model": model,
            "messages": messages,
            "tools": tools,
            "tool_choice": "auto",
            "temperature": 0.0
        }
        
        async with httpx.AsyncClient(timeout=timeout) as client:
            try:
                response = await client.post(
                    f"{base_url}/chat/completions",
                    json=payload,
                    headers=headers
                )
                if response.status_code != 200:
                    log.error("gateway_llm_tool_check_failed", status=response.status_code, body=response.text)
                    return JSONResponse(
                        status_code=response.status_code,
                        content={"message": f"LLM API error: {response.text}"}
                    )
                return JSONResponse(content=response.json())
            except Exception as exc:
                log.error("gateway_tool_check_exception", error=str(exc))
                return JSONResponse(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    content={"message": f"Failed to connect to LLM: {str(exc)}"}
                )
    
    # Otherwise (no tools), we stream the final response from Groq back to Node.js
    else:
        payload = {
            "model": model,
            "messages": messages,
            "stream": True,
            "temperature": 0.7
        }
        
        async def event_generator():
            try:
                async with httpx.AsyncClient(timeout=timeout) as client:
                    async with client.stream(
                        "POST",
                        f"{base_url}/chat/completions",
                        json=payload,
                        headers=headers
                    ) as response:
                        if response.status_code != 200:
                            yield f"data: [ERROR] LLM returned status {response.status_code}\n\n"
                            return
                        
                        import json
                        async for line in response.aiter_lines():
                            if line.startswith("data: "):
                                data_str = line[6:].strip()
                                if data_str == "[DONE]":
                                    break
                                try:
                                    data_json = json.loads(data_str)
                                    chunk = data_json["choices"][0]["delta"].get("content", "")
                                    if chunk:
                                        yield f'data: {{"text": {json.dumps(chunk)}}}\n\n'
                                except Exception:
                                    continue
                        yield "data: [DONE]\n\n"
            except Exception as exc:
                log.error("gateway_stream_exception", error=str(exc))
                yield f"data: [ERROR] Connection to LLM failed: {str(exc)}\n\n"
                
        response_headers = {
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
        return StreamingResponse(event_generator(), media_type="text/event-stream", headers=response_headers)

