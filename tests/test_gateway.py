"""
Unit tests for the Node.js API Gateway chat route, including authentication header verification.
"""
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, MagicMock, patch
from app.main import app

client = TestClient(app)

HEADERS = {
    "x-api-key": "gym_elite_ai_key_xyz123",
    "x-api-secret": "gym_elite_ai_secret_abc789"
}


def test_gateway_chat_unauthorized():
    """Test that requests without valid credentials return 401."""
    payload = {
        "messages": [{"role": "user", "content": "Hello!"}]
    }
    # No headers
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 401
    assert "Invalid API Key or Secret" in response.json()["message"]

    # Wrong credentials
    wrong_headers = {"x-api-key": "wrong", "x-api-secret": "wrong"}
    response = client.post("/api/chat", json=payload, headers=wrong_headers)
    assert response.status_code == 401


def test_gateway_chat_with_tools():
    """Test initial tool check call on /api/chat with valid auth."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "choices": [
            {
                "message": {
                    "role": "assistant",
                    "tool_calls": [
                        {
                            "id": "call_1",
                            "type": "function",
                            "function": {
                                "name": "get_revenue",
                                "arguments": "{}"
                            }
                        }
                    ]
                }
            }
        ]
    }
    
    # Patch httpx.AsyncClient.post
    with patch("httpx.AsyncClient.post", return_value=mock_response):
        payload = {
            "messages": [{"role": "user", "content": "What is the revenue?"}],
            "tools": [{"type": "function", "function": {"name": "get_revenue", "description": "Get revenue"}}]
        }
        response = client.post("/api/chat", json=payload, headers=HEADERS)
        assert response.status_code == 200
        data = response.json()
        assert "choices" in data
        assert len(data["choices"][0]["message"]["tool_calls"]) == 1
        assert data["choices"][0]["message"]["tool_calls"][0]["function"]["name"] == "get_revenue"


def test_gateway_chat_streaming():
    """Test final text stream call on /api/chat with valid auth."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    
    # Async generator to mock response.aiter_lines()
    async def mock_aiter_lines():
        yield 'data: {"choices": [{"delta": {"content": "Hello"}}]}'
        yield ''
        yield 'data: [DONE]'
        yield ''
        
    mock_response.aiter_lines = mock_aiter_lines
    
    # Mock stream context manager
    mock_stream_ctx = MagicMock()
    mock_stream_ctx.__aenter__ = AsyncMock(return_value=mock_response)
    mock_stream_ctx.__aexit__ = AsyncMock(return_value=None)
    
    with patch("httpx.AsyncClient.stream", return_value=mock_stream_ctx):
        payload = {
            "messages": [{"role": "user", "content": "Hello!"}]
        }
        response = client.post("/api/chat", json=payload, headers=HEADERS)
        assert response.status_code == 200
        assert "text/event-stream" in response.headers["content-type"]
        
        content = response.text
        assert 'data: {"text": "Hello"}' in content
        assert 'data: [DONE]' in content
