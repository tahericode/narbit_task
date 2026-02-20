from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from src.models.dtos.auth.repository.user_repository_dto import (
    CreateUserCommand,
    GetUserByEmailQuery,
    GetUserByIdQuery,
    UserResponse,
)
from src.repositories.auth.adapters.user_postgres_adapter import UserPostgresAdapter


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    def _get_adapter(self) -> UserPostgresAdapter:
        return UserPostgresAdapter(self.session)

    async def create_user(self, command: CreateUserCommand) -> UserResponse:
        adapter = self._get_adapter()
        return await adapter.create_user(command)

    async def get_user_by_email(self, query: GetUserByEmailQuery) -> Optional[UserResponse]:
        adapter = self._get_adapter()
        return await adapter.get_user_by_email(query)

    async def get_user_by_id(self, query: GetUserByIdQuery) -> Optional[UserResponse]:
        adapter = self._get_adapter()
        return await adapter.get_user_by_id(query)

