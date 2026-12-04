from pydantic import BaseModel, Field, ConfigDict

class PredictionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    message: str = Field(min_length=1, max_length=2000)

class PredictionResponse(BaseModel):
    message: str
    category: str | None = None
    intent: str | None = None
    confidence: float | None = None
    status: str
