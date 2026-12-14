import pytest
from unittest.mock import MagicMock, patch

from google.genai.errors import ClientError

from app.providers.gemini import GeminiProvider
from app.providers.exceptions import ProviderRateLimitError, ProviderTimeoutError, ProviderAuthenticationError, ProviderConnectionError
from httpx2 import TimeoutException, ConnectError


def test_gemini_rate_limit():

    provider = GeminiProvider()

    with patch.object(
        provider.client.models,
        "generate_content",
        side_effect=ClientError(
            429,
            {"error": {"message": "Rate limit exceeded"}}
        )
    ):

        with pytest.raises(ProviderRateLimitError):
            provider.generate("Explain artificial intelligence")


def test_gemini_authentication_error_401():

    provider = GeminiProvider()

    with patch.object(
        provider.client.models,
        "generate_content",
        side_effect=ClientError(
            401,
            {"error": {"message": "Invalid API key"}}
        )
    ):

        with pytest.raises(ProviderAuthenticationError):
            provider.generate("Explain artificial intelligence")


def test_gemini_authentication_error_403():

    provider = GeminiProvider()

    with patch.object(
        provider.client.models,
        "generate_content",
        side_effect=ClientError(
            403,
            {"error": {"message": "Permission denied"}}
        )
    ):

        with pytest.raises(ProviderAuthenticationError):
            provider.generate("Explain artificial intelligence")




def test_gemini_timeout():

    provider = GeminiProvider()

    with patch.object(
        provider.client.models,
        "generate_content",
        side_effect=TimeoutException("Request timed out")
    ):

        with pytest.raises(ProviderTimeoutError):
            provider.generate("Explain artificial intelligence")

def test_gemini_connection_error():

    provider = GeminiProvider()

    with patch.object(
        provider.client.models,
        "generate_content",
        side_effect=ConnectError("Connection failed")
    ):

        with pytest.raises(ProviderConnectionError):
            provider.generate("Explain artificial intelligence")