from abc import ABC, abstractmethod
from app.schemas.llm import LLMResponse


class BaseLLMProvider(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_instruction: str | None = None,
    ) -> LLMResponse:
        pass