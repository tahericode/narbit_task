"""Repository DTOs for user operations."""
from uuid import UUID

from pydantic import BaseModel, EmailStr


class CreateUserCommand(BaseModel):
    """Command to create a new user."""

    email: EmailStr
    username: str
    hashed_password: str


class GetUserByEmailQuery(BaseModel):
    """Query to get user by email."""

    email: EmailStr


class GetUserByIdQuery(BaseModel):
    """Query to get user by ID."""

    user_id: UUID


class UserResponse(BaseModel):
    """Response DTO for user data from repository."""

    id: UUID
    email: str
    username: str
    hashed_password: str
    is_active: bool

    class Config:
        from_attributes = True

