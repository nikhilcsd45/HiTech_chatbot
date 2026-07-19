"""
LLM Answer Refiner.
Combines retrieved context docs with the query and refines it via Groq.
If the best score is very high and matches completely, can return it directly.
Otherwise, refines it to format precisely according to the query.
"""
import structlog
from app.llm.groq_client import get_llm_client
from app.llm.prompts import KNOWLEDGE_BASE_SYSTEM_PROMPT

log = structlog.get_logger(__name__)


async def refine_knowledge_response(query: str, search_results: list[dict]) -> str:
    """
    Formulates a response by feeding retrieved Q&A context to the LLM.
    """
    if not search_results:
        return "I'm sorry, I couldn't find any information about that in the documentation."

    # Direct return if exact high-confidence match exists and user request is simple
    # but as per requirements, we pass it to the LLM to write a natural conversation response.
    # We build the context block.
    context_blocks = []
    for idx, doc in enumerate(search_results):
        context_blocks.append(
            f"Result {idx+1} (Category: {doc['category']}):\n"
            f"Question: {doc['question']}\n"
            f"Answer: {doc['answer']}\n"
        )

    context_str = "\n---\n".join(context_blocks)

    system_prompt = KNOWLEDGE_BASE_SYSTEM_PROMPT.format(context=context_str)

    messages = [
        {"role": "user", "content": query}
    ]

    llm = get_llm_client()
    try:
        refined_answer = await llm.chat(
            system_prompt=system_prompt,
            messages=messages,
            temperature=0.3,  # lower temp for factual documentation lookup
        )
        return refined_answer
    except Exception as exc:
        log.error("knowledge_refine_failed", error=str(exc))
        # Fallback to the top result's direct answer if LLM fails
        return f"Based on documentation: {search_results[0]['answer']}"


async def stream_refine_knowledge_response(query: str, search_results: list[dict]):
    """
    Formulates a streaming response by feeding retrieved Q&A context to the LLM.
    """
    if not search_results:
        yield "I'm sorry, I couldn't find any information about that in the documentation."
        return

    context_blocks = []
    for idx, doc in enumerate(search_results):
        context_blocks.append(
            f"Result {idx+1} (Category: {doc['category']}):\n"
            f"Question: {doc['question']}\n"
            f"Answer: {doc['answer']}\n"
        )

    context_str = "\n---\n".join(context_blocks)
    system_prompt = KNOWLEDGE_BASE_SYSTEM_PROMPT.format(context=context_str)

    messages = [
        {"role": "user", "content": query}
    ]

    llm = get_llm_client()
    try:
        async for chunk in llm.stream_chat(
            system_prompt=system_prompt,
            messages=messages,
            temperature=0.3,
        ):
            yield chunk
    except Exception as exc:
        log.error("knowledge_stream_refine_failed", error=str(exc))
        yield f"Based on documentation: {search_results[0]['answer']}"
