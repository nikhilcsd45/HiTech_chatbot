"""
Chat API Endpoint.
Exposes the main chat interaction pipeline.
"""
import structlog
import json
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse

from app.db.models import ChatRequest, ChatResponse, MessageRole, IntentType
from app.dependencies import get_gym_owner_id
from app.core.classifier import classify_query_intent
from app.core.session_manager import get_or_create_session, get_session_history, append_message_to_session
from app.core.response_composer import compose_chat_response
from app.handlers.generic_handler import handle_generic_query
from app.handlers.analytics_handler import handle_analytics_query
from app.handlers.knowledge_handler import handle_knowledge_query
from app.config import get_settings

log = structlog.get_logger(__name__)
settings = get_settings()

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/")
async def process_chat_message(
    request: ChatRequest,
    stream: bool = False,
    gym_owner_id: str = Depends(get_gym_owner_id),
):
    """
    Unified chat endpoint.
    Classifies the user's query and routes to Path 1, 2, or 3 handlers,
    maintains per-owner history in MongoDB, and returns refined conversational replies.
    Supports streaming response if stream=True query parameter is provided.
    """
    query = request.query.strip()
    log.info("chat_request_received", gym_owner_id=gym_owner_id, query=query[:100], stream=stream)

    if stream:
        async def event_generator():
            # 1. Retrieve or initialise Chat Session
            session = await get_or_create_session(gym_owner_id, request.session_id)
            session_id = session.session_id

            # 2. Get past history for context window
            history = await get_session_history(gym_owner_id, session_id, settings.context_window_messages)

            # Save user message to session history
            await append_message_to_session(gym_owner_id, session_id, MessageRole.USER, query)

            # 3. Intent Classification (GENERIC | ANALYTICS | KNOWLEDGE_BASE)
            intent = await classify_query_intent(query)
            log.info("streaming_intent_determined", session_id=session_id, intent=intent)

            # Send initial event with session_id and intent
            yield f'data: {{"session_id": "{session_id}", "intent": "{intent.value}", "text": ""}}\n\n'

            accumulated_text = ""
            try:
                if intent == IntentType.GENERIC:
                    messages = [{"role": "user" if msg.role == "user" else "assistant", "content": msg.content} for msg in history]
                    messages.append({"role": "user", "content": query})
                    
                    from app.llm.groq_client import get_llm_client
                    llm = get_llm_client()
                    from app.llm.prompts import GENERIC_SYSTEM_PROMPT
                    async for chunk in llm.stream_chat(system_prompt=GENERIC_SYSTEM_PROMPT, messages=messages, temperature=0.7):
                        accumulated_text += chunk
                        yield f'data: {{"text": {json.dumps(chunk)}}}\n\n'

                elif intent == IntentType.ANALYTICS:
                    from app.handlers.analytics_handler import stream_analytics_query
                    async for chunk in stream_analytics_query(query, gym_owner_id, history):
                        accumulated_text += chunk
                        yield f'data: {{"text": {json.dumps(chunk)}}}\n\n'

                elif intent == IntentType.KNOWLEDGE_BASE:
                    from app.knowledge.vector_search import search_vector_store
                    from app.knowledge.refiner import stream_refine_knowledge_response

                    search_results = await search_vector_store(query)
                    if not search_results:
                        msg = "I'm sorry, I couldn't find any information about that in the Gymelite documentation."
                        accumulated_text = msg
                        yield f'data: {{"text": {json.dumps(msg)}}}\n\n'
                    else:
                        async for chunk in stream_refine_knowledge_response(query, search_results):
                            accumulated_text += chunk
                            yield f'data: {{"text": {json.dumps(chunk)}}}\n\n'
                else:
                    msg = "I encountered an issue processing that."
                    accumulated_text = msg
                    yield f'data: {{"text": {json.dumps(msg)}}}\n\n'
            except Exception as exc:
                log.error("streaming_chat_failed", error=str(exc))
                msg = f" [Error: {str(exc)}]"
                accumulated_text += msg
                yield f'data: {{"text": {json.dumps(msg)}}}\n\n'

            # 5. Save assistant response to session history
            await append_message_to_session(gym_owner_id, session_id, MessageRole.ASSISTANT, accumulated_text, intent)
            yield 'data: [DONE]\n\n'

        response_headers = {
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
        return StreamingResponse(event_generator(), media_type="text/event-stream", headers=response_headers)

    else:
        # Original Non-Streaming Path
        # 1. Retrieve or initialise Chat Session
        session = await get_or_create_session(gym_owner_id, request.session_id)
        session_id = session.session_id

        # 2. Get past history for context window
        history = await get_session_history(gym_owner_id, session_id, settings.context_window_messages)

        # Save user message to session history
        await append_message_to_session(gym_owner_id, session_id, MessageRole.USER, query)

        # 3. Intent Classification (GENERIC | ANALYTICS | KNOWLEDGE_BASE)
        intent = await classify_query_intent(query)
        log.info("intent_determined", session_id=session_id, intent=intent)

        # 4. Route query to corresponding handler
        reply_text = ""
        metadata = {"intent": intent.value}

        try:
            if intent == IntentType.GENERIC:
                reply_text = await handle_generic_query(query, history)
            elif intent == IntentType.ANALYTICS:
                reply_text = await handle_analytics_query(query, gym_owner_id, history)
            elif intent == IntentType.KNOWLEDGE_BASE:
                reply_text = await handle_knowledge_query(query, history)
            else:
                raise ValueError(f"Unknown intent: {intent}")
        except Exception as exc:
            log.error("routing_failed", error=str(exc), session_id=session_id)
            reply_text = "I encountered an issue processing that. Could you rephrase your question?"
            metadata["error"] = str(exc)

        # 5. Save assistant response to session history
        await append_message_to_session(gym_owner_id, session_id, MessageRole.ASSISTANT, reply_text, intent)

        # 6. Compose and return the API JSON output
        return compose_chat_response(session_id, gym_owner_id, intent, reply_text, metadata)
