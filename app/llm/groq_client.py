"""
Groq LLM client (OpenAI-compatible API).
Uses httpx for async calls + tenacity for automatic retries.
To switch providers, change LLM_BASE_URL, LLM_MODEL, LLM_API_KEY in .env.
"""
import httpx
import structlog
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)

from app.llm.base import BaseLLMClient
from app.config import get_settings

log = structlog.get_logger(__name__)
settings = get_settings()


class GroqLLMClient(BaseLLMClient):
    """
    Async LLM client that talks to any OpenAI-compatible endpoint.
    Default: Groq — change env vars to use OpenAI, Together, etc.
    """

    def __init__(self):
        self._base_url = settings.llm_base_url.rstrip("/")
        self._api_key = settings.llm_api_key
        self._model = settings.llm_model
        self._timeout = settings.llm_timeout_seconds

    @retry(
        stop=stop_after_attempt(settings.llm_max_retries),
        wait=wait_exponential(multiplier=1, min=1, max=8),
        retry=retry_if_exception_type((httpx.TimeoutException, httpx.NetworkError)),
        reraise=True,
    )
    async def chat(
        self,
        system_prompt: str,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 1024,
    ) -> str:
        """
        Fire a chat completion request.  Messages format:
            [{"role": "user", "content": "..."}, ...]
        System prompt is prepended automatically.
        """
        payload = {
            "model": self._model,
            "messages": [{"role": "system", "content": system_prompt}] + messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

        log.debug("llm_request", model=self._model, num_messages=len(messages))

        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(
                f"{self._base_url}/chat/completions",
                json=payload,
                headers=headers,
            )

        if response.status_code != 200:
            log.error(
                "llm_error",
                status=response.status_code,
                body=response.text[:300],
            )
            raise RuntimeError(
                f"LLM API returned {response.status_code}: {response.text[:200]}"
            )

        data = response.json()
        reply: str = data["choices"][0]["message"]["content"]
        log.debug("llm_response_ok", tokens=data.get("usage", {}).get("total_tokens"))
        return reply.strip()

    async def stream_chat(
        self,
        system_prompt: str,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 1024,
    ):
        """Send a streaming chat completion request."""
        import json
        payload = {
            "model": self._model,
            "messages": [{"role": "system", "content": system_prompt}] + messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": True,
        }

        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

        log.debug("llm_stream_request", model=self._model, num_messages=len(messages))

        async with httpx.AsyncClient(timeout=self._timeout) as client:
            async with client.stream(
                "POST",
                f"{self._base_url}/chat/completions",
                json=payload,
                headers=headers,
            ) as response:
                if response.status_code != 200:
                    log.error("llm_stream_error", status=response.status_code)
                    raise RuntimeError(f"LLM API returned {response.status_code}")
                
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data_str = line[6:].strip()
                        if data_str == "[DONE]":
                            break
                        try:
                            data_json = json.loads(data_str)
                            chunk = data_json["choices"][0]["delta"].get("content", "")
                            if chunk:
                                yield chunk
                        except Exception:
                            continue


# ── Singleton factory ────────────────────────────────────────────────────────
_llm_client: BaseLLMClient | None = None


def get_llm_client() -> BaseLLMClient:
    """Return the configured LLM client singleton."""
    global _llm_client
    if _llm_client is None:
        # Future: inspect settings.llm_provider and return correct impl
        _llm_client = GroqLLMClient()
    return _llm_client
