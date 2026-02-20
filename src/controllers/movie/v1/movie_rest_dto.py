"""REST DTOs for movie endpoints."""
from typing import Optional

from pydantic import BaseModel

from src.models.types.movie_status_type import MovieStatus


class CreateMovieRequest(BaseModel):
    """Request DTO for creating a movie."""

    title: str
    genre: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
    description: Optional[str] = None
    status: MovieStatus = MovieStatus.WANT_TO_WATCH


class UpdateMovieRequest(BaseModel):
    """Request DTO for updating a movie."""

    title: Optional[str] = None
    genre: Optional[str] = None
    director: Optional[str] = None
    year: Optional[int] = None
    description: Optional[str] = None


class UpdateMovieStatusRequest(BaseModel):
    """Request DTO for updating movie status."""

    status: MovieStatus


class UpdateMovieRatingRequest(BaseModel):
    """Request DTO for updating movie rating."""

    rating: float


class MovieResponse(BaseModel):
    """Response DTO for movie data."""

    id: str
    user_id: str
    title: str
    genre: Optional[str]
    director: Optional[str]
    year: Optional[int]
    description: Optional[str]
    status: MovieStatus
    rating: Optional[float]
    created_at: str
    updated_at: str


class MovieListResponse(BaseModel):
    """Response DTO for movie list."""

    movies: list[MovieResponse]
    total: int
    limit: int
    offset: int


class MovieStatsResponse(BaseModel):
    """Response DTO for movie statistics."""

    total_movies: int
    by_status: dict[str, int]
    by_genre: dict[str, int]
    average_rating: Optional[float]
    total_watched: int

