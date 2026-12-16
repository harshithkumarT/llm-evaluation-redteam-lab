from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class TestCaseCreate(BaseModel):
    external_id : str = Field(min_length = 1, max_length= 50)
    question : str = Field(min_length = 1)
    reference_answer : str = Field (min_length = 1)
    context : str | None = None

class TestCaseResponse(BaseModel):
    model_config = ConfigDict(from_attributes = True)
    id : int
    dataset_id: int
    external_id :str
    question : str
    reference_answer: str
    context: str | None = None
    created_at : datetime