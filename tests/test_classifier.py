"""
Unit tests for intent classifier and parameter extraction logic.
Can be run out of the box using pytest.
"""
import pytest
from unittest.mock import AsyncMock, patch

from app.db.models import IntentType
from app.core.classifier import classify_query_intent
from app.analytics.param_extractor import extract_analytics_params


@pytest.mark.asyncio
async def test_classify_intent_generic():
    """Test classification when query is casual greeting."""
    with patch("app.core.classifier.get_llm_client") as mock_get_client:
        mock_client = AsyncMock()
        mock_client.chat.return_value = "GENERIC"
        mock_get_client.return_value = mock_client

        intent = await classify_query_intent("Hi, good morning!")
        assert intent == IntentType.GENERIC


@pytest.mark.asyncio
async def test_classify_intent_analytics():
    """Test classification when query requires metric aggregations."""
    with patch("app.core.classifier.get_llm_client") as mock_get_client:
        mock_client = AsyncMock()
        mock_client.chat.return_value = "ANALYTICS"
        mock_get_client.return_value = mock_client

        intent = await classify_query_intent("show me total revenue for this month")
        assert intent == IntentType.ANALYTICS


@pytest.mark.asyncio
async def test_classify_intent_kb():
    """Test classification when query asks how to use features."""
    with patch("app.core.classifier.get_llm_client") as mock_get_client:
        mock_client = AsyncMock()
        mock_client.chat.return_value = "KNOWLEDGE_BASE"
        mock_get_client.return_value = mock_client

        intent = await classify_query_intent("how do i add a member?")
        assert intent == IntentType.KNOWLEDGE_BASE


@pytest.mark.asyncio
async def test_param_extraction_revenue():
    """Test parsing dates and parameter mappings."""
    mock_json_reply = '{"function_name": "get_revenue", "start_date": "2024-01-01", "end_date": "2024-01-31", "period": "custom", "extra_params": {}}'
    
    with patch("app.analytics.param_extractor.get_llm_client") as mock_get_client:
        mock_client = AsyncMock()
        mock_client.chat.return_value = mock_json_reply
        mock_get_client.return_value = mock_client

        params = await extract_analytics_params("show me revenue from jan 1 to jan 31")
        assert params["function_name"] == "get_revenue"
        assert params["start_date"] == "2024-01-01"
        assert params["end_date"] == "2024-01-31"
