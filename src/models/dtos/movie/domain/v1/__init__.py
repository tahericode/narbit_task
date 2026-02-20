"""Domain DTOs for movie logic layer."""
from src.models.dtos.movie.domain.v1.movie_domain_dto import (
    CreateMovieDomainDTO,
    MovieDomainDTO,
    MovieFilterDomainDTO,
    MovieStatsDomainDTO,
    UpdateMovieDomainDTO,
    UpdateMovieRatingDomainDTO,
    UpdateMovieStatusDomainDTO,
)

__all__ = [
    "CreateMovieDomainDTO",
    "UpdateMovieDomainDTO",
    "UpdateMovieStatusDomainDTO",
    "UpdateMovieRatingDomainDTO",
    "MovieDomainDTO",
    "MovieFilterDomainDTO",
    "MovieStatsDomainDTO",
]

