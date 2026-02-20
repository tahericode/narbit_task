"""Domain DTOs for movie logic layer."""
from typing import Optional
from uuid import UUID

from pydantic import BaseModel

from src.models.types.movie_status_type import MovieStatus


class CreateMovieDomainDTO(BaseModel):
    """DTO for creating a movie in domain layer."""

    user_id: UUID
    title: str
    genre: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
    description: Optional[str] = None
    status: MovieStatus = MovieStatus.WANT_TO_WATCH


class UpdateMovieDomainDTO(BaseModel):
    """DTO for updating a movie in domain layer."""

    title: Optional[str] = None
    genre: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
    description: Optional[str] = None


class UpdateMovieStatusDomainDTO(BaseModel):
    """DTO for updating movie status."""

    status: MovieStatus


class UpdateMovieRatingDomainDTO(BaseModel):
    """DTO for updating movie rating."""

    rating: float


class MovieDomainDTO(BaseModel):
    """DTO for movie data in domain layer."""

    id: UUID
    user_id: UUID
    title: str
    genre: Optional[str]
    director: Optional[str]
    year: Optional[int]
    description: Optional[str]
    status: MovieStatus
    rating: Optional[float]
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True


class MovieFilterDomainDTO(BaseModel):
    """DTO for filtering movies."""

    status: Optional[MovieStatus] = None
    genre: Optional[str] = None
    min_rating: Optional[float] = None
    max_rating: Optional[float] = None
    limit: int = 50
    offset: int = 0


class MovieStatsDomainDTO(BaseModel):
    """DTO for movie statistics."""

    total_movies: int
    by_status: dict[str, int]
    by_genre: dict[str, int]
    average_rating: Optional[float]
    total_watched: int

