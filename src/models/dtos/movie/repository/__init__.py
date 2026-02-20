"""Repository DTOs for movies."""
from src.models.dtos.movie.repository.movie_repository_dto import (
    CreateMovieCommand,
    DeleteMovieCommand,
    GetMovieByIdQuery,
    GetMoviesQuery,
    MovieResponse,
    UpdateMovieCommand,
    UpdateMovieRatingCommand,
    UpdateMovieStatusCommand,
)

__all__ = [
    "CreateMovieCommand",
    "UpdateMovieCommand",
    "UpdateMovieStatusCommand",
    "UpdateMovieRatingCommand",
    "DeleteMovieCommand",
    "GetMovieByIdQuery",
    "GetMoviesQuery",
    "MovieResponse",
]

