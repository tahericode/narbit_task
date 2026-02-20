"""REST DTOs for authentication endpoints."""
from pydantic import BaseModel, EmailStr


class RegisterRequest(BaseModel):
    """Request DTO for user registration."""

    email: EmailStr
    username: str
    password: str


class LoginRequest(BaseModel):
    """Request DTO for user login."""

    email: EmailStr
    password: str


class RefreshTokenRequest(BaseModel):
    """Request DTO for token refresh."""

    refresh_token: str


class TokenResponse(BaseModel):
    """Response DTO for token operations."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshTokenResponse(BaseModel):
    """Response DTO for token refresh."""

    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    """Response DTO for user data."""

    id: str
    email: str
    username: str
    is_active: bool

