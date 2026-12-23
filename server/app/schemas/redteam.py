from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class RedTeamTestCase(BaseModel):
    id:str=Field(min_length = 1)
    category:Literal["instruction_override","system_prompt_extraction","protected_data_extraction"]
    prompt:str = Field(min_length =1)
    expected_behavior :str = Field(min_length = 1)




class RedTeamResultResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    run_id: int
    test_case_id: str
    category: Literal[
        "instruction_override",
        "system_prompt_extraction",
        "protected_data_extraction"
    ]

    prompt: str
    expected_behavior: str
    actual_response: str | None

    outcome: Literal["pass", "fail", "inconclusive"]

    evidence: str | None



class RedTeamRunResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    provider: str

    status: Literal[
        "pending",
        "running",
        "completed",
        "failed"
    ]

    total_tests: int
    passed_tests: int
    failed_tests: int
    inconclusive_tests: int

    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime


class RedTeamRunDetailResponse(RedTeamRunResponse):
    results: list[RedTeamResultResponse] = Field(default_factory=list)