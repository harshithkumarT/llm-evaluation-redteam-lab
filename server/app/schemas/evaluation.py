
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Request schema
class EvaluationRunCreate(BaseModel):
    dataset_id: int = Field(gt=0)
    provider: Literal["gemini"] = "gemini"


# Individual case result response
class EvaluationCaseResultResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    test_case_id: int
    generated_response: str | None
    exact_match_score: float | None
    semantic_similarity_score: float | None
    latency_ms: float | None
    input_tokens: int | None
    output_tokens: int | None
    status: Literal["pending", "completed", "failed"]
    created_at: datetime


# Evaluation run summary response
class EvaluationRunResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    dataset_id: int
    status: Literal["pending", "running", "completed", "failed"]
    total_cases: int
    completed_cases: int
    failed_cases: int
    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime


# Evaluation run detail response
class EvaluationRunDetailResponse(EvaluationRunResponse):
    case_results: list[EvaluationCaseResultResponse] = Field(
        default_factory=list
    )


class EvaluationResult(BaseModel):
    metric_name: str
    score: float
    explanation: str