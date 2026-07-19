"""
PDF parsing and structured Q&A extraction utility.
Extracts raw text using pypdf, parses standard structured format via regex,
and falls back to LLM-based parsing for unstructured documents.
"""
import re
import json
import asyncio
import structlog
from pypdf import PdfReader
from app.llm.groq_client import get_llm_client

log = structlog.get_logger(__name__)

SYSTEM_PROMPT = """
You are an expert data formatting assistant. Your job is to read unstructured or semi-structured documentation text and extract high-quality, comprehensive Question & Answer (Q&A) pairs from it.

For each Q&A pair:
1. The question must be a clear, realistic user query about the systems, features, or processes mentioned in the text.
2. The answer must be detailed, accurate, and completely grounded in the provided text.
3. Classify each pair into a relevant category (e.g. "dashboard", "members", "billing", "settings", "general").
4. Provide a few relevant tags (e.g. ["membership", "reports"]).

Your output must be a valid JSON array of objects, and NOTHING else. Do not wrap it in any markdown code blocks, do not write any introductory or concluding text.

Example output:
[
  {
    "question": "What is the Dashboard in Gymelite?",
    "answer": "The Dashboard provides a quick overview of gym performance, member stats, and revenue.",
    "category": "dashboard",
    "tags": ["dashboard", "overview"]
  }
]
"""


def extract_raw_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts text page-by-page from the given PDF file.
    """
    log.info("extracting_text_from_pdf", path=pdf_path)
    reader = PdfReader(pdf_path)
    text_parts = []
    
    for i, page in enumerate(reader.pages):
        page_text = page.extract_text()
        if page_text:
            text_parts.append(page_text)
            
    total_text = "\n\n--- PAGE BREAK ---\n\n".join(text_parts)
    log.info("text_extracted", page_count=len(reader.pages), character_count=len(total_text))
    return total_text


def parse_structured_qa(text: str) -> list[dict]:
    """
    Attempts to parse text that is already in a clean, structured Q&A format using regex.
    Matches patterns like:
    Q: [Question]
    A: [Answer]
    Category: [Category] (Optional)
    Tags: [Tag1, Tag2] (Optional)
    """
    # Regex to capture Q/Question and A/Answer blocks
    pattern = r"(?:Q|Question):\s*(.*?)\n\s*(?:A|Answer):\s*(.*?)(?=\n\s*(?:Q|Question):|\Z)"
    matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)
    
    entries = []
    for q, a in matches:
        category = "general"
        tags = []
        answer_clean = a.strip()
        
        # Search for both category and tags first in the full text block
        cat_match = re.search(r"\n\s*Category:\s*(.*?)(?:\n|\Z)", answer_clean, re.IGNORECASE)
        tags_match = re.search(r"\n\s*Tags:\s*(.*?)(?:\n|\Z)", answer_clean, re.IGNORECASE)
        
        boundary_idx = len(answer_clean)
        
        if cat_match:
            category = cat_match.group(1).strip()
            boundary_idx = min(boundary_idx, cat_match.start())
            
        if tags_match:
            tags = [t.strip() for t in tags_match.group(1).split(",") if t.strip()]
            boundary_idx = min(boundary_idx, tags_match.start())
            
        # The clean answer is everything before the metadata boundary
        answer_clean = answer_clean[:boundary_idx].strip()
        
        entries.append({
            "question": q.strip(),
            "answer": answer_clean,
            "category": category.lower(),
            "tags": tags
        })
        
    return entries


async def extract_qa_via_llm_chunk(chunk: str) -> list[dict]:
    """
    Calls the configured LLM client to extract Q&A entries from a text chunk.
    """
    client = get_llm_client()
    messages = [{"role": "user", "content": f"Extract Q&A pairs from this documentation segment:\n\n{chunk}"}]
    
    try:
        reply = await client.chat(
            system_prompt=SYSTEM_PROMPT,
            messages=messages,
            temperature=0.2,
            max_tokens=2048
        )
        
        # Clean potential markdown output
        reply_clean = reply.strip()
        if reply_clean.startswith("```"):
            lines = reply_clean.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            reply_clean = "\n".join(lines).strip()
            
        parsed = json.loads(reply_clean)
        if isinstance(parsed, list):
            return parsed
        elif isinstance(parsed, dict) and "entries" in parsed:
            return parsed["entries"]
        else:
            log.warning("llm_returned_invalid_structure", reply=reply[:200])
            return []
    except Exception as exc:
        log.error("llm_extraction_chunk_failed", error=str(exc))
        return []


def chunk_text(text: str, chunk_size: int = 8000, overlap: int = 500) -> list[str]:
    """
    Splits a large string into overlapping chunks.
    """
    chunks = []
    start = 0
    text_len = len(text)
    
    while start < text_len:
        end = min(start + chunk_size, text_len)
        chunks.append(text[start:end])
        if end == text_len:
            break
        start += chunk_size - overlap
        
    return chunks


async def parse_pdf_to_qa_async(pdf_path: str, force_ai: bool = False) -> list[dict]:
    """
    Extracts and formats Q&A records from a PDF file.
    """
    text = extract_raw_text_from_pdf(pdf_path)
    if not text.strip():
        log.warning("empty_pdf_no_content")
        return []
        
    if not force_ai:
        structured = parse_structured_qa(text)
        if len(structured) >= 3:
            log.info("using_pattern_based_parsing", count=len(structured))
            return structured
            
    # Fallback to LLM extraction
    log.info("falling_back_to_llm_extraction", text_len=len(text))
    chunks = chunk_text(text)
    
    tasks = [extract_qa_via_llm_chunk(chunk) for chunk in chunks]
    results = await asyncio.gather(*tasks)
    
    all_entries = []
    for chunk_results in results:
        if chunk_results:
            all_entries.extend(chunk_results)
            
    log.info("llm_extraction_completed", total_entries=len(all_entries))
    return all_entries


def parse_pdf_to_qa(pdf_path: str, force_ai: bool = False) -> list[dict]:
    """
    Synchronous wrapper for parse_pdf_to_qa_async, suitable for Celery background tasks.
    """
    return asyncio.run(parse_pdf_to_qa_async(pdf_path, force_ai))
