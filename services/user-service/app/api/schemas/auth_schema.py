"""Authentication API Schemas."""
from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    """Request schema for user registration."""

    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    password: str = Field(..., min_length=8)
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    role: Literal["customer", "vendor"] = "customer"
    phone: Optional[str] = Field(None, max_length=20)


class RegisterResponse(BaseModel):
    """Response schema for user registration."""

    id: str
    email: str
    username: str
    role: str
    full_name: str
    created_at: datetime


class LoginRequest(BaseModel):
    """Request schema for user login."""

    username: str
    password: str


class LoginResponse(BaseModel):
    """Response schema for user login."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class RefreshTokenRequest(BaseModel):
    """Request schema for token refresh."""

    refresh_token: str


class RefreshTokenResponse(BaseModel):
    """Response schema for token refresh."""

    access_token: str
    token_type: str = "bearer"
    expires_in: int

