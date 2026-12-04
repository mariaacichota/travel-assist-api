from pydantic import BaseModel, ConfigDict, Field

class ReservationRequest(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)
    destination: str = Field(min_length=1, max_length=200)

class ReservationResponse(BaseModel):
    id: int
    destination: str
    status: str
