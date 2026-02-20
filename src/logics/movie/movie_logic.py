from typing import List, Optional
from uuid import UUID

from src.exceptions import AuthorizationError, NotFoundError, ValidationError
from src.models.dtos.movie.domain.v1.movie_domain_dto import (
    CreateMovieDomainDTO,
    MovieDomainDTO,
    MovieFilterDomainDTO,
    MovieStatsDomainDTO,
    UpdateMovieDomainDTO,
    UpdateMovieRatingDomainDTO,
    UpdateMovieStatusDomainDTO,
)
from src.models.dtos.movie.repository.movie_repository_dto import (
    CreateMovieCommand,
    DeleteMovieCommand,
    GetMovieByIdQuery,
    GetMoviesQuery,
    UpdateMovieCommand,
    UpdateMovieRatingCommand,
    UpdateMovieStatusCommand,
)
from src.models.types.movie_status_type import MovieStatus
from src.repositories.auth.user_repository import UserRepository
from src.repositories.movie.movie_repository import MovieRepository


class MovieLogic:
    def __init__(self, movie_repository: MovieRepository, user_repository: UserRepository):
        self.movie_repository = movie_repository
        self.user_repository = user_repository

    async def create_movie(self, dto: CreateMovieDomainDTO) -> MovieDomainDTO:
        user = await self.user_repository.get_user_by_id(
            GetUserByIdQuery(user_id=dto.user_id)
        )
        if not user:
            raise NotFoundError("User not found")

        movie_response = await self.movie_repository.create_movie(
            CreateMovieCommand(
                user_id=dto.user_id,
                title=dto.title,
                genre=dto.genre,
                director=dto.director,
                year=dto.year,
                description=dto.description,
                status=dto.status,
            )
        )

        return self._map_to_domain_dto(movie_response)

    async def get_movie(self, movie_id: UUID, user_id: UUID) -> MovieDomainDTO:
        movie_response = await self.movie_repository.get_movie_by_id(
            GetMovieByIdQuery(movie_id=movie_id, user_id=user_id)
        )
        if not movie_response:
            raise NotFoundError("Movie not found")

        return self._map_to_domain_dto(movie_response)

    async def get_movies(
        self, user_id: UUID, filter_dto: MovieFilterDomainDTO
    ) -> List[MovieDomainDTO]:
        movies_response = await self.movie_repository.get_movies(
            GetMoviesQuery(
                user_id=user_id,
                status=filter_dto.status,
                genre=filter_dto.genre,
                min_rating=filter_dto.min_rating,
                max_rating=filter_dto.max_rating,
                limit=filter_dto.limit,
                offset=filter_dto.offset,
            )
        )

        return [self._map_to_domain_dto(movie) for movie in movies_response]

    async def update_movie(
        self, movie_id: UUID, user_id: UUID, dto: UpdateMovieDomainDTO
    ) -> MovieDomainDTO:
        existing_movie = await self.movie_repository.get_movie_by_id(
            GetMovieByIdQuery(movie_id=movie_id, user_id=user_id)
        )
        if not existing_movie:
            raise NotFoundError("Movie not found")

        movie_response = await self.movie_repository.update_movie(
            movie_id, user_id, UpdateMovieCommand(**dto.model_dump(exclude_unset=True))
        )
        if not movie_response:
            raise NotFoundError("Movie not found")

        return self._map_to_domain_dto(movie_response)

    async def update_movie_status(
        self, movie_id: UUID, user_id: UUID, dto: UpdateMovieStatusDomainDTO
    ) -> MovieDomainDTO:
        existing_movie = await self.movie_repository.get_movie_by_id(
            GetMovieByIdQuery(movie_id=movie_id, user_id=user_id)
        )
        if not existing_movie:
            raise NotFoundError("Movie not found")

        movie_response = await self.movie_repository.update_movie_status(
            movie_id, user_id, UpdateMovieStatusCommand(status=dto.status)
        )
        if not movie_response:
            raise NotFoundError("Movie not found")

        return self._map_to_domain_dto(movie_response)

    async def update_movie_rating(
        self, movie_id: UUID, user_id: UUID, dto: UpdateMovieRatingDomainDTO
    ) -> MovieDomainDTO:
        if not (1 <= dto.rating <= 5):
            raise ValidationError("Rating must be between 1 and 5")

        existing_movie = await self.movie_repository.get_movie_by_id(
            GetMovieByIdQuery(movie_id=movie_id, user_id=user_id)
        )
        if not existing_movie:
            raise NotFoundError("Movie not found")

        if existing_movie.status != MovieStatus.WATCHED.value:
            raise ValidationError("Can only rate watched movies")

        movie_response = await self.movie_repository.update_movie_rating(
            movie_id, user_id, UpdateMovieRatingCommand(rating=dto.rating)
        )
        if not movie_response:
            raise NotFoundError("Movie not found")

        return self._map_to_domain_dto(movie_response)

    async def delete_movie(self, movie_id: UUID, user_id: UUID) -> None:
        existing_movie = await self.movie_repository.get_movie_by_id(
            GetMovieByIdQuery(movie_id=movie_id, user_id=user_id)
        )
        if not existing_movie:
            raise NotFoundError("Movie not found")

        deleted = await self.movie_repository.delete_movie(
            DeleteMovieCommand(movie_id=movie_id, user_id=user_id)
        )
        if not deleted:
            raise NotFoundError("Movie not found")

    async def get_movie_stats(self, user_id: UUID) -> MovieStatsDomainDTO:
        stats = await self.movie_repository.get_movie_stats(user_id)
        return MovieStatsDomainDTO(**stats)

    def _map_to_domain_dto(self, movie_response) -> MovieDomainDTO:
        from datetime import datetime
        
        created_at = movie_response.created_at
        updated_at = movie_response.updated_at
        
        if isinstance(created_at, datetime):
            created_at_str = created_at.isoformat()
        else:
            created_at_str = str(created_at)
            
        if isinstance(updated_at, datetime):
            updated_at_str = updated_at.isoformat()
        else:
            updated_at_str = str(updated_at)
        
        return MovieDomainDTO(
            id=movie_response.id,
            user_id=movie_response.user_id,
            title=movie_response.title,
            genre=movie_response.genre,
            director=movie_response.director,
            year=movie_response.year,
            description=movie_response.description,
            status=MovieStatus(movie_response.status),
            rating=movie_response.rating,
            created_at=created_at_str,
            updated_at=updated_at_str,
        )

