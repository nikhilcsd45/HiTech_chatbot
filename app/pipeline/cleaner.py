"""
Data Pipeline: Data Cleaning & Normalisation.
Cleans raw question and answer texts, strips HTML elements, and normalises spacing.
"""
import bleach
import structlog

log = structlog.get_logger(__name__)


def clean_text(text: str) -> str:
    """
    Sanitises text by removing HTML tags and normalising spaces.
    """
    if not text:
        return ""
    
    # 1. Strip HTML tags (prevent XSS/HTML pollution)
    clean = bleach.clean(text, tags=[], strip=True)

    # 2. Normalise spacing (remove extra returns, tabs, double spaces)
    clean = " ".join(clean.split())

    return clean.strip()


def clean_kb_records(records: list[dict]) -> list[dict]:
    """
    Runs text cleaning over a batch of KB documents.
    """
    cleaned_records = []
    for rec in records:
        cleaned_question = clean_text(rec.get("question", ""))
        cleaned_answer = clean_text(rec.get("answer", ""))

        if not cleaned_question or not cleaned_answer:
            log.warning("skipping_empty_kb_record", record_id=str(rec.get("_id")))
            continue

        cleaned_records.append({
            "source_id": rec["_id"],  # keep original reference
            "question": cleaned_question,
            "answer": cleaned_answer,
            "category": rec.get("category", "general"),
        })

    log.info("kb_records_cleaned", original_count=len(records), cleaned_count=len(cleaned_records))
    return cleaned_records
