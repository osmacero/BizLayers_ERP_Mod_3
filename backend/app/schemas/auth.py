from typing import Literal

from pydantic import BaseModel, EmailStr


UserRole = Literal["manager", "consultor"]


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: UserRole