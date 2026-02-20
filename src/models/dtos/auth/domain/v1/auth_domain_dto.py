"""Domain DTOs for authentication logic layer."""
from uuid import UUID

from pydantic import BaseModel, EmailStr


class RegisterUserDomainDTO(BaseModel):
    """DTO for user registration in domain layer."""

    email: EmailStr
    username: str
    password: str


class UserDomainDTO(BaseModel):
    """DTO for user data in domain layer."""

    id: UUID
    email: str
    username: str
    is_active: bool

    class Config:
        from_attributes = True

