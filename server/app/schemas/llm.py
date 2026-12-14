from pydantic import BaseModel
from typing import Optional

class LLMResponse(BaseModel):
    text:str
    model:str
    latency_ms:float
    input_tokens:Optional[int] = None
    output_tokens: Optional[int] = None