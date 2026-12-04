from pydantic import BaseModel, ConfigDict, Field

class ClassificationRequest(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)
    text: str = Field(min_length=1, max_length=2000)

class ClassificationResponse(BaseModel):
    intent: str
    probability: float = Field(ge=0, le=1)
