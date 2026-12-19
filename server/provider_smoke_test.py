from app.providers.gemini import GeminiProvider
from app.schemas.llm import LLMResponse
provider = GeminiProvider()

result = provider.generate(
    "Explain what an LLM is in two sentences."
)

# Verify response type
assert isinstance(result, LLMResponse)

# Verify response fields
assert isinstance(result.text, str)
assert result.model == "gemini-3.5-flash-lite"
assert result.latency_ms > 0

print("Response:", result.text)
print("Model:", result.model)
print("Latency:", result.latency_ms, "ms")
print("Input tokens:", result.input_tokens)
print("Output tokens:", result.output_tokens)
print("All checks passed!")