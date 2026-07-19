"""
Abstract base class for LLM clients.
Swap provider by implementing this interface.
"""
from abc import ABC, abstractmethod


class BaseLLMClient(ABC):

    @abstractmethod
    async def chat(
        self,
        system_prompt: str,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 1024,
    ) -> str:
        """
        Send a chat completion request.

        Args:
            system_prompt: The system instruction for the model.
            messages: List of {"role": "user"|"assistant", "content": str}
            temperature: Sampling temperature (0 = deterministic).
            max_tokens: Maximum tokens in the response.

        Returns:
            The assistant's reply as a plain string.
        """
        ...

    @abstractmethod
    async def stream_chat(
        self,
        system_prompt: str,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 1024,
    ):
        """
        Send a streaming chat completion request.
        Yields chunks of the assistant's reply as strings.
        """
        ...

