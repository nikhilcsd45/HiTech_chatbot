"""
Path 3 Handler: Knowledge Base / How-to Queries.
Performs cosine search and refines the matches into conversational instructions.
"""
import structlog
from app.knowledge.vector_search import search_vector_store
from app.knowledge.refiner import refine_knowledge_response
from app.db.models import ChatMessage

log = structlog.get_logger(__name__)


async def handle_knowledge_query(query: str, history: list[ChatMessage]) -> str:
    """
    1. Runs Cosine similarity over local knowledge vectors.
    2. Sends matching documentation blocks to Groq.
    3. LLM returns a tailored answer.
    """
    log.info("handling_knowledge_query", query=query)

    # 1. Perform Cosine Similarity vector search
    search_results = await search_vector_store(query)

    if not search_results:
        log.warning("knowledge_no_results", query=query)
        return "I'm sorry, I couldn't find any information about that in the Gymelite documentation."

    # 2. Rerank and refine answer via LLM
    refined_answer = await refine_knowledge_response(query, search_results)
    return refined_answer
