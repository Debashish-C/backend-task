from pydantic import BaseModel, Field
from typing import Optional


# Returned After Login/Register
class TokenResponse(BaseModel):
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")


# Used Internally After Decoding JWT
class TokenPayload(BaseModel):
    user_id: Optional[str] = Field(default=None)
    email: Optional[str] = Field(default=None)
