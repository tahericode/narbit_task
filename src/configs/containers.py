from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.logics.auth.auth_logic import AuthLogic
from src.logics.movie.movie_logic import MovieLogic
from src.repositories.auth.user_repository import UserRepository
from src.repositories.movie.movie_repository import MovieRepository


def get_user_repository(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> UserRepository:
    return UserRepository(session=db)


def get_movie_repository(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> MovieRepository:
    return MovieRepository(session=db)


def get_auth_logic(
    user_repository: Annotated[UserRepository, Depends(get_user_repository)]
) -> AuthLogic:
    return AuthLogic(user_repository=user_repository)


def get_movie_logic(
    movie_repository: Annotated[MovieRepository, Depends(get_movie_repository)],
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
) -> MovieLogic:
    return MovieLogic(
        movie_repository=movie_repository,
        user_repository=user_repository,
    )
