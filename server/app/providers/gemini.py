from google import genai
from google.genai import types
from google.genai.errors import ClientError

from dotenv import load_dotenv
from app.providers.base import BaseLLMProvider
from app.schemas.llm import LLMResponse
from app.providers.exceptions import (
    ProviderAuthenticationError,
    ProviderTimeoutError,
    ProviderRateLimitError,
    ProviderConnectionError
)
from httpx2 import TimeoutException, ConnectError
import os
import time

load_dotenv()


class GeminiProvider(BaseLLMProvider):
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini_APi_KEY is missing!")

        self.client = genai.Client(
            api_key = api_key,
            http_options = types.HttpOptions(
                timeout = 30000
            )
        )


    def generate(self, prompt: str) ->LLMResponse:
        start_time = time.perf_counter()

        try:
            response = self.client.models.generate_content(
                model= "gemini-3.5-flash-lite",
                contents = prompt
            )

        except TimeoutException as error:
            raise ProviderTimeoutError(
                "Gemini request timed out. please tyr again"

            ) from error 

        except ConnectError as error:
            raise ProviderConnectionError(
               "Unable to connect to Gemini. Check your internet connection"
             )from error
        
        except ClientError as error:
            if error.code in(401, 403):
                raise ProviderAuthenticationError(
                    "Gemini Authentication failed. Check your API key and permissions."
                ) from error

            elif error.code == 429:
                raise ProviderRateLimitError(
                "Gemini rate limit exceeded. Please try again later."
            )from error

        else: raise

        
        latency = (time.perf_counter() - start_time)*1000

        usage = response.usage_metadata
        return LLMResponse(
            text= response.text or "",
            model = "gemini-3.5-flash-lite",
            latency_ms= latency,
            input_tokens = usage.prompt_token_count if usage else None,
            output_tokens = usage.candidates_token_count if usage else None
        )