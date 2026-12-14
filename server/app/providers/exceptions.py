class  ProviderAuthenticationError(Exception):
    pass

class ProviderTimeoutError(Exception):
    pass

class ProviderRateLimitError(Exception):
    """Raised when the LLM provider rate limit is exceeded."""
    pass

class ProviderConnectionError(Exception):
    """Raised when the application cannot connect to the LLM provider."""
    pass