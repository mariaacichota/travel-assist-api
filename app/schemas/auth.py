from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str

from pydantic import ConfigDict, Field, SecretStr
from typing import Literal

class LoginRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    username: str = Field(min_length=1, max_length=100)
    password: SecretStr = Field(min_length=1, max_length=256)
    grant_type: Literal['password', ''] = 'password'
    scope: str = ''
    client_id: str | None = None
    client_secret: SecretStr | None = None
