from typing import List, Optional
from uuid import UUID

from sqlalchemy import and_, func, select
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
from src.models.entities.movie_entity import MovieEntity
from src.models.types.movie_status_type import MovieStatus


class MoviePostgresAdapter:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_movie(self, command: CreateMovieCommand) -> MovieResponse:
        movie = MovieEntity(
            user_id=command.user_id,
            title=command.title,
            genre=command.genre,
            director=command.director,
            year=command.year,
            description=command.description,
            status=command.status.value,
        )
        self.session.add(movie)
        await self.session.flush()
        await self.session.refresh(movie)
        return MovieResponse.model_validate(movie)

    async def update_movie(self, movie_id: UUID, user_id: UUID, command: UpdateMovieCommand) -> Optional[MovieResponse]:
        stmt = select(MovieEntity).where(
            and_(MovieEntity.id == movie_id, MovieEntity.user_id == user_id, MovieEntity.is_deleted == False)
        )
        result = await self.session.execute(stmt)
        movie = result.scalar_one_or_none()
        if not movie:
            return None

        update_data = command.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(movie, key, value)

        await self.session.flush()
        await self.session.refresh(movie)
        return MovieResponse.model_validate(movie)

    async def update_movie_status(
        self, movie_id: UUID, user_id: UUID, command: UpdateMovieStatusCommand
    ) -> Optional[MovieResponse]:
        stmt = select(MovieEntity).where(
            and_(MovieEntity.id == movie_id, MovieEntity.user_id == user_id, MovieEntity.is_deleted == False)
        )
        result = await self.session.execute(stmt)
        movie = result.scalar_one_or_none()
        if not movie:
            return None

        movie.status = command.status.value
        await self.session.flush()
        await self.session.refresh(movie)
        return MovieResponse.model_validate(movie)

    async def update_movie_rating(
        self, movie_id: UUID, user_id: UUID, command: UpdateMovieRatingCommand
    ) -> Optional[MovieResponse]:
        stmt = select(MovieEntity).where(
            and_(
                MovieEntity.id == movie_id,
                MovieEntity.user_id == user_id,
                MovieEntity.is_deleted == False,
                MovieEntity.status == MovieStatus.WATCHED.value,
            )
        )
        result = await self.session.execute(stmt)
        movie = result.scalar_one_or_none()
        if not movie:
            return None

        movie.rating = command.rating
        await self.session.flush()
        await self.session.refresh(movie)
        return MovieResponse.model_validate(movie)

    async def delete_movie(self, command: DeleteMovieCommand) -> bool:
        stmt = select(MovieEntity).where(
            and_(
                MovieEntity.id == command.movie_id,
                MovieEntity.user_id == command.user_id,
                MovieEntity.is_deleted == False,
            )
        )
        result = await self.session.execute(stmt)
        movie = result.scalar_one_or_none()
        if not movie:
            return False

        movie.is_deleted = True
        await self.session.flush()
        return True

    async def get_movie_by_id(self, query: GetMovieByIdQuery) -> Optional[MovieResponse]:
        stmt = select(MovieEntity).where(
            and_(
                MovieEntity.id == query.movie_id,
                MovieEntity.user_id == query.user_id,
                MovieEntity.is_deleted == False,
            )
        )
        result = await self.session.execute(stmt)
        movie = result.scalar_one_or_none()
        if movie:
            return MovieResponse.model_validate(movie)
        return None

    async def get_movies(self, query: GetMoviesQuery) -> List[MovieResponse]:
        stmt = select(MovieEntity).where(
            and_(MovieEntity.user_id == query.user_id, MovieEntity.is_deleted == False)
        )

        if query.status:
            stmt = stmt.where(MovieEntity.status == query.status.value)
        if query.genre:
            stmt = stmt.where(MovieEntity.genre == query.genre)
        if query.min_rating is not None:
            stmt = stmt.where(MovieEntity.rating >= query.min_rating)
        if query.max_rating is not None:
            stmt = stmt.where(MovieEntity.rating <= query.max_rating)

        stmt = stmt.order_by(MovieEntity.created_at.desc())
        stmt = stmt.limit(query.limit).offset(query.offset)

        result = await self.session.execute(stmt)
        movies = result.scalars().all()
        return [MovieResponse.model_validate(movie) for movie in movies]

    async def get_movie_stats(self, user_id: UUID) -> dict:
        total_stmt = select(func.count(MovieEntity.id)).where(
            and_(MovieEntity.user_id == user_id, MovieEntity.is_deleted == False)
        )
        total_result = await self.session.execute(total_stmt)
        total_movies = total_result.scalar() or 0

        status_stmt = (
            select(MovieEntity.status, func.count(MovieEntity.id))
            .where(and_(MovieEntity.user_id == user_id, MovieEntity.is_deleted == False))
            .group_by(MovieEntity.status)
        )
        status_result = await self.session.execute(status_stmt)
        by_status = {row[0]: row[1] for row in status_result.all()}

        genre_stmt = (
            select(MovieEntity.genre, func.count(MovieEntity.id))
            .where(
                and_(
                    MovieEntity.user_id == user_id,
                    MovieEntity.is_deleted == False,
                    MovieEntity.genre.isnot(None),
                )
            )
            .group_by(MovieEntity.genre)
        )
        genre_result = await self.session.execute(genre_stmt)
        by_genre = {row[0]: row[1] for row in genre_result.all() if row[0]}

        rating_stmt = select(func.avg(MovieEntity.rating)).where(
            and_(
                MovieEntity.user_id == user_id,
                MovieEntity.is_deleted == False,
                MovieEntity.rating.isnot(None),
            )
        )
        rating_result = await self.session.execute(rating_stmt)
        average_rating = rating_result.scalar()

        watched_stmt = select(func.count(MovieEntity.id)).where(
            and_(
                MovieEntity.user_id == user_id,
                MovieEntity.is_deleted == False,
                MovieEntity.status == MovieStatus.WATCHED.value,
            )
        )
        watched_result = await self.session.execute(watched_stmt)
        total_watched = watched_result.scalar() or 0

        return {
            "total_movies": total_movies,
            "by_status": by_status,
            "by_genre": by_genre,
            "average_rating": float(average_rating) if average_rating else None,
            "total_watched": total_watched,
        }

