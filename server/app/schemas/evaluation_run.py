
from datetime import datetime

from pydantic import BaseModel, ConfigDict


# 1. Request schema
class EvaluationRunCreate(BaseModel):
    provider: str = "gemini"


# 2. Evaluation case result response
class EvaluationCaseResultResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    run_id: int
    test_case_id: int

    generated_response: str | None

    exact_match_score: float | None
    semantic_similarity_score: float | None

    latency_ms: float | None

    input_tokens: int | None
    output_tokens: int | None

    status: str
    error_message: str | None

    created_at: datetime


# 3. Evaluation run response
class EvaluationRunResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    dataset_id: int

    status: str

    total_cases: int
    completed_cases: int
    failed_cases: int

    started_at: datetime | None
    completed_at: datetime | None

    created_at: datetime


# 4. Detailed evaluation run response
class EvaluationRunDetailResponse(EvaluationRunResponse):
    case_results: list[EvaluationCaseResultResponse] = []
