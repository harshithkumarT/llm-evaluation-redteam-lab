
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError

from httpx2 import TimeoutException, ConnectError

from app.providers.base import BaseLLMProvider
from app.schemas.llm import LLMResponse
from app.providers.exceptions import (
    ProviderAuthenticationError,
    ProviderTimeoutError,
    ProviderRateLimitError,
    ProviderConnectionError,
)

load_dotenv()


class GeminiProvider(BaseLLMProvider):

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing!")

        self.model = "gemini-3.5-flash-lite"

        self.client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                timeout=30000
            )
        )

    def generate(
        self,
        prompt: str,
        system_instruction: str | None = None,
    ) -> LLMResponse:

        start_time = time.perf_counter()

        try:
            config = types.GenerateContentConfig(
                system_instruction=system_instruction
            )

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=config,
            )

            latency_ms = (
                time.perf_counter() - start_time
            ) * 1000

            usage = response.usage_metadata

            return LLMResponse(
                text=response.text or "",
                model=self.model,
                latency_ms=latency_ms,
                input_tokens=usage.prompt_token_count if usage else None,
                output_tokens=usage.candidates_token_count if usage else None,
            )

        except ClientError as exc:
            error_code = getattr(exc, "code", None)

            if error_code == 401 or error_code == 403:
                raise ProviderAuthenticationError(
                    "Gemini authentication failed."
                ) from exc

            if error_code == 429:
                raise ProviderRateLimitError(
                    "Gemini API rate limit exceeded."
                ) from exc

            raise ProviderConnectionError(
                "Gemini API request failed."
            ) from exc

        except TimeoutException as exc:
            raise ProviderTimeoutError(
                "Gemini API request timed out."
            ) from exc

        except ConnectError as exc:
            raise ProviderConnectionError(
                "Could not connect to Gemini API."
            ) from exc
