from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class DatasetCreate(BaseModel):
    name: str = Field(min_length = 1, max_length = 150)
    description: str | None = None


class DatasetResponse(BaseModel):
    model_config = ConfigDict(from_attributes = True)
    
    id : int
    name : str
    description : str | None = None
    created_at : datetime
