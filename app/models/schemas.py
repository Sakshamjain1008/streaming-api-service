
from pydantic import BaseModel, Field
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class GenerateRequest(BaseModel):

    prompt: str = Field(
        min_length=1,
        max_length=5000,
        description="User's input prompt"
    )

    max_tokens: int = Field(
        default=500,
        ge=1,
        le=4000
    )

    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0
    )


class GenerateResponse(BaseModel):
    success: bool
    id: int
    prompt: str
    message: str


class GenerationHistoryResponse(BaseModel):
    id: int
    prompt: str
    response: str
    max_tokens: int
    temperature: float
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
