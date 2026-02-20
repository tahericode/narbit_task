"""Movie controller."""
from typing import Annotated, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status

from src.configs.containers import get_movie_logic
from src.logics.movie.movie_logic import MovieLogic
from src.models.dtos.movie.domain.v1.movie_domain_dto import (
    CreateMovieDomainDTO,
    MovieFilterDomainDTO,
    UpdateMovieDomainDTO,
    UpdateMovieRatingDomainDTO,
    UpdateMovieStatusDomainDTO,
)
from src.models.types.movie_status_type import MovieStatus
from src.utils.dependencies import get_current_user_id
from src.controllers.movie.v1.movie_rest_dto import (
    CreateMovieRequest,
    MovieListResponse,
    MovieResponse,
    MovieStatsResponse,
    UpdateMovieRequest,
    UpdateMovieRatingRequest,
    UpdateMovieStatusRequest,
)

router = APIRouter()


@router.post("", status_code=status.HTTP_201_CREATED, response_model=MovieResponse)
async def create_movie(
    request: CreateMovieRequest,
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
):
    """Create a new movie."""
    movie_domain = await movie_logic.create_movie(
        CreateMovieDomainDTO(
            user_id=user_id,
            title=request.title,
            genre=request.genre,
            director=request.director,
            year=request.year,
            description=request.description,
            status=request.status,
        )
    )
    return MovieResponse(
        id=str(movie_domain.id),
        user_id=str(movie_domain.user_id),
        title=movie_domain.title,
        genre=movie_domain.genre,
        director=movie_domain.director,
        year=movie_domain.year,
        description=movie_domain.description,
        status=movie_domain.status,
        rating=movie_domain.rating,
        created_at=movie_domain.created_at,
        updated_at=movie_domain.updated_at,
    )


@router.get("", response_model=MovieListResponse)
async def get_movies(
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
    status: Optional[MovieStatus] = Query(None),
    genre: Optional[str] = Query(None),
    min_rating: Optional[float] = Query(None),
    max_rating: Optional[float] = Query(None),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    """Get movies with filters."""
    movies_domain = await movie_logic.get_movies(
        user_id,
        MovieFilterDomainDTO(
            status=status,
            genre=genre,
            min_rating=min_rating,
            max_rating=max_rating,
            limit=limit,
            offset=offset,
        ),
    )
    return MovieListResponse(
        movies=[
            MovieResponse(
                id=str(m.id),
                user_id=str(m.user_id),
                title=m.title,
                genre=m.genre,
                director=m.director,
                year=m.year,
                description=m.description,
                status=m.status,
                rating=m.rating,
                created_at=m.created_at,
                updated_at=m.updated_at,
            )
            for m in movies_domain
        ],
        total=len(movies_domain),
        limit=limit,
        offset=offset,
    )


@router.get("/{movie_id}", response_model=MovieResponse)
async def get_movie(
    movie_id: UUID,
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
):
    """Get a movie by ID."""
    movie_domain = await movie_logic.get_movie(movie_id, user_id)
    return MovieResponse(
        id=str(movie_domain.id),
        user_id=str(movie_domain.user_id),
        title=movie_domain.title,
        genre=movie_domain.genre,
        director=movie_domain.director,
        year=movie_domain.year,
        description=movie_domain.description,
        status=movie_domain.status,
        rating=movie_domain.rating,
        created_at=movie_domain.created_at,
        updated_at=movie_domain.updated_at,
    )


@router.put("/{movie_id}", response_model=MovieResponse)
async def update_movie(
    movie_id: UUID,
    request: UpdateMovieRequest,
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
):
    """Update a movie."""
    movie_domain = await movie_logic.update_movie(
        movie_id, user_id, UpdateMovieDomainDTO(**request.model_dump(exclude_unset=True))
    )
    return MovieResponse(
        id=str(movie_domain.id),
        user_id=str(movie_domain.user_id),
        title=movie_domain.title,
        genre=movie_domain.genre,
        director=movie_domain.director,
        year=movie_domain.year,
        description=movie_domain.description,
        status=movie_domain.status,
        rating=movie_domain.rating,
        created_at=movie_domain.created_at,
        updated_at=movie_domain.updated_at,
    )


@router.patch("/{movie_id}/status", response_model=MovieResponse)
async def update_movie_status(
    movie_id: UUID,
    request: UpdateMovieStatusRequest,
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
):
    """Update movie status."""
    movie_domain = await movie_logic.update_movie_status(
        movie_id, user_id, UpdateMovieStatusDomainDTO(status=request.status)
    )
    return MovieResponse(
        id=str(movie_domain.id),
        user_id=str(movie_domain.user_id),
        title=movie_domain.title,
        genre=movie_domain.genre,
        director=movie_domain.director,
        year=movie_domain.year,
        description=movie_domain.description,
        status=movie_domain.status,
        rating=movie_domain.rating,
        created_at=movie_domain.created_at,
        updated_at=movie_domain.updated_at,
    )


@router.patch("/{movie_id}/rating", response_model=MovieResponse)
async def update_movie_rating(
    movie_id: UUID,
    request: UpdateMovieRatingRequest,
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
):
    """Rate a movie."""
    movie_domain = await movie_logic.update_movie_rating(
        movie_id, user_id, UpdateMovieRatingDomainDTO(rating=request.rating)
    )
    return MovieResponse(
        id=str(movie_domain.id),
        user_id=str(movie_domain.user_id),
        title=movie_domain.title,
        genre=movie_domain.genre,
        director=movie_domain.director,
        year=movie_domain.year,
        description=movie_domain.description,
        status=movie_domain.status,
        rating=movie_domain.rating,
        created_at=movie_domain.created_at,
        updated_at=movie_domain.updated_at,
    )


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_movie(
    movie_id: UUID,
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
):
    """Delete a movie."""
    await movie_logic.delete_movie(movie_id, user_id)


@router.get("/stats", response_model=MovieStatsResponse)
async def get_movie_stats(
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    movie_logic: Annotated[MovieLogic, Depends(get_movie_logic)],
):
    """Get movie statistics."""
    stats_domain = await movie_logic.get_movie_stats(user_id)
    return MovieStatsResponse(
        total_movies=stats_domain.total_movies,
        by_status=stats_domain.by_status,
        by_genre=stats_domain.by_genre,
        average_rating=stats_domain.average_rating,
        total_watched=stats_domain.total_watched,
    )

