from typing import Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.dtos.auth.repository.user_repository_dto import (
    CreateUserCommand,
    GetUserByEmailQuery,
    GetUserByIdQuery,
    UserResponse,
)
from src.models.entities.user_entity import UserEntity


class UserPostgresAdapter:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_user(self, command: CreateUserCommand) -> UserResponse:
        user = UserEntity(
            email=command.email,
            username=command.username,
            hashed_password=command.hashed_password,
        )
        self.session.add(user)
        await self.session.flush()
        await self.session.refresh(user)
        return UserResponse.model_validate(user)

    async def get_user_by_email(self, query: GetUserByEmailQuery) -> Optional[UserResponse]:
        stmt = select(UserEntity).where(UserEntity.email == query.email)
        result = await self.session.execute(stmt)
        user = result.scalar_one_or_none()
        if user:
            return UserResponse.model_validate(user)
        return None

    async def get_user_by_id(self, query: GetUserByIdQuery) -> Optional[UserResponse]:
        stmt = select(UserEntity).where(UserEntity.id == query.user_id)
        result = await self.session.execute(stmt)
        user = result.scalar_one_or_none()
        if user:
            return UserResponse.model_validate(user)
        return None

