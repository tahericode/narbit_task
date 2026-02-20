from typing import List, Optional
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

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
from src.repositories.movie.adapters.movie_postgres_adapter import MoviePostgresAdapter


class MovieRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    def _get_adapter(self) -> MoviePostgresAdapter:
        return MoviePostgresAdapter(self.session)

    async def create_movie(self, command: CreateMovieCommand) -> MovieResponse:
        adapter = self._get_adapter()
        return await adapter.create_movie(command)

    async def update_movie(
        self, movie_id: UUID, user_id: UUID, command: UpdateMovieCommand
    ) -> Optional[MovieResponse]:
        adapter = self._get_adapter()
        return await adapter.update_movie(movie_id, user_id, command)

    async def update_movie_status(
        self, movie_id: UUID, user_id: UUID, command: UpdateMovieStatusCommand
    ) -> Optional[MovieResponse]:
        adapter = self._get_adapter()
        return await adapter.update_movie_status(movie_id, user_id, command)

    async def update_movie_rating(
        self, movie_id: UUID, user_id: UUID, command: UpdateMovieRatingCommand
    ) -> Optional[MovieResponse]:
        adapter = self._get_adapter()
        return await adapter.update_movie_rating(movie_id, user_id, command)

    async def delete_movie(self, command: DeleteMovieCommand) -> bool:
        adapter = self._get_adapter()
        return await adapter.delete_movie(command)

    async def get_movie_by_id(self, query: GetMovieByIdQuery) -> Optional[MovieResponse]:
        adapter = self._get_adapter()
        return await adapter.get_movie_by_id(query)

    async def get_movies(self, query: GetMoviesQuery) -> List[MovieResponse]:
        adapter = self._get_adapter()
        return await adapter.get_movies(query)

    async def get_movie_stats(self, user_id: UUID) -> dict:
        adapter = self._get_adapter()
        return await adapter.get_movie_stats(user_id)

