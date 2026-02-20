"""Repository DTOs for movie operations."""
from typing import Optional
from uuid import UUID

from pydantic import BaseModel

from src.models.types.movie_status_type import MovieStatus


class CreateMovieCommand(BaseModel):
    """Command to create a new movie."""

    user_id: UUID
    title: str
    genre: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
    description: Optional[str] = None
    status: MovieStatus = MovieStatus.WANT_TO_WATCH


class UpdateMovieCommand(BaseModel):
    """Command to update a movie."""

    title: Optional[str] = None
    genre: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
    description: Optional[str] = None


class UpdateMovieStatusCommand(BaseModel):
    """Command to update movie status."""

    status: MovieStatus


class UpdateMovieRatingCommand(BaseModel):
    """Command to update movie rating."""

    rating: float


class DeleteMovieCommand(BaseModel):
    """Command to soft delete a movie."""

    movie_id: UUID
    user_id: UUID


class GetMovieByIdQuery(BaseModel):
    """Query to get movie by ID."""

    movie_id: UUID
    user_id: UUID


class GetMoviesQuery(BaseModel):
    """Query to get movies with filters."""

    user_id: UUID
    status: Optional[MovieStatus] = None
    genre: Optional[str] = None
    min_rating: Optional[float] = None
    max_rating: Optional[float] = None
    limit: int = 50
    offset: int = 0


class MovieResponse(BaseModel):
    """Response DTO for movie data from repository."""

    id: UUID
    user_id: UUID
    title: str
    genre: Optional[str]
    director: Optional[str]
    year: Optional[int]
    description: Optional[str]
    status: str
    rating: Optional[float]
    is_deleted: bool
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True

