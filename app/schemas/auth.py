from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class LoginRequest(BaseModel):
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)


class RegisterRequest(BaseModel):
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)
    username: str = Field(min_length=1)


class Token(BaseModel):
    access_token: str = Field(min_length=1)
    token_type: str = Field(min_length=1)


class AuthCreate(BaseModel):
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)
    username: str = Field(min_length=1)


class AuthUpdate(BaseModel):
    email: Optional[str] = Field(default=None, min_length=1)
    password: Optional[str] = Field(default=None, min_length=1)
    username: Optional[str] = Field(default=None, min_length=1)


class AuthResponse(BaseModel):
    id: int
    email: str = Field(min_length=1)
    username: str = Field(min_length=1)
    model_config = ConfigDict(from_attributes=True)
