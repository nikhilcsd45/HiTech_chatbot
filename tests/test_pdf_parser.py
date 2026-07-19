"""
Unit tests for the PDF parser and Q&A extraction module.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from app.pipeline.pdf_parser import (
    parse_structured_qa,
    chunk_text,
    parse_pdf_to_qa_async,
)


def test_parse_structured_qa_basic():
    """Test regex parsing of structured Q&A format."""
    structured_text = """
    Question: What is Gymelite?
    Answer: Gymelite is a gym management software.
    Category: general
    Tags: gym, software, description

    Q: How do I add a member?
    A: Go to Members panel and click Add Member.
    Category: members
    Tags: members, creation
    """
    
    entries = parse_structured_qa(structured_text)
    assert len(entries) == 2
    
    assert entries[0]["question"] == "What is Gymelite?"
    assert entries[0]["answer"] == "Gymelite is a gym management software."
    assert entries[0]["category"] == "general"
    assert entries[0]["tags"] == ["gym", "software", "description"]
    
    assert entries[1]["question"] == "How do I add a member?"
    assert entries[1]["answer"] == "Go to Members panel and click Add Member."
    assert entries[1]["category"] == "members"
    assert entries[1]["tags"] == ["members", "creation"]


def test_chunk_text():
    """Test splitting text into overlapping chunks."""
    long_text = "abcdefghij"  # 10 chars
    # Chunk size 4, overlap 2
    # Chunk 1: indices 0-4 ("abcd")
    # Next start = 4 - 2 = 2
    # Chunk 2: indices 2-6 ("cdef")
    # Next start = 6 - 2 = 4
    # Chunk 3: indices 4-8 ("efgh")
    # Next start = 8 - 2 = 6
    # Chunk 4: indices 6-10 ("ghij")
    # Next start = 10 - 2 = 8
    # Chunk 5: indices 8-10 ("ij") -> loop ends
    chunks = chunk_text(long_text, chunk_size=4, overlap=2)
    assert len(chunks) == 4
    assert chunks[0] == "abcd"
    assert chunks[1] == "cdef"
    assert chunks[2] == "efgh"
    assert chunks[3] == "ghij"


@pytest.mark.asyncio
async def test_parse_pdf_to_qa_async_llm_fallback():
    """Test falling back to LLM parsing when regex matches are fewer than 3."""
    mock_pdf_text = "This is a page of unstructured gym software documentation. It describes how settings work."
    
    # Mock extract_raw_text_from_pdf
    with patch("app.pipeline.pdf_parser.extract_raw_text_from_pdf", return_value=mock_pdf_text):
        # Mock get_llm_client
        with patch("app.pipeline.pdf_parser.get_llm_client") as mock_get_client:
            mock_client = AsyncMock()
            mock_json_reply = """
            [
              {
                "question": "How do settings work?",
                "answer": "Settings can be customized in the admin panel.",
                "category": "settings",
                "tags": ["settings"]
              }
            ]
            """
            mock_client.chat.return_value = mock_json_reply
            mock_get_client.return_value = mock_client
            
            entries = await parse_pdf_to_qa_async("/mock/path.pdf", force_ai=True)
            
            assert len(entries) == 1
            assert entries[0]["question"] == "How do settings work?"
            assert entries[0]["answer"] == "Settings can be customized in the admin panel."
            assert entries[0]["category"] == "settings"
            assert entries[0]["tags"] == ["settings"]
