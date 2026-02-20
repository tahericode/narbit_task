from typing import Optional
from uuid import UUID

from src.exceptions import AuthenticationError, ConflictError, NotFoundError
from src.models.dtos.auth.domain.v1.auth_domain_dto import (
    RegisterUserDomainDTO,
    UserDomainDTO,
)
from src.models.dtos.auth.repository.user_repository_dto import (
    CreateUserCommand,
    GetUserByEmailQuery,
    GetUserByIdQuery,
)
from src.repositories.auth.user_repository import UserRepository
from src.utils.jwt import JWTService
from src.utils.password import hash_password, verify_password


class AuthLogic:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def register_user(self, dto: RegisterUserDomainDTO) -> UserDomainDTO:
        existing_user = await self.user_repository.get_user_by_email(
            GetUserByEmailQuery(email=dto.email)
        )
        if existing_user:
            raise ConflictError("User with this email already exists")

        hashed_password = hash_password(dto.password)
        user_response = await self.user_repository.create_user(
            CreateUserCommand(
                email=dto.email,
                username=dto.username,
                hashed_password=hashed_password,
            )
        )

        return UserDomainDTO(
            id=user_response.id,
            email=user_response.email,
            username=user_response.username,
            is_active=user_response.is_active,
        )

    async def authenticate_user(self, email: str, password: str) -> tuple[UserDomainDTO, str, str]:
        user_response = await self.user_repository.get_user_by_email(
            GetUserByEmailQuery(email=email)
        )
        if not user_response:
            raise AuthenticationError("Invalid email or password")

        if not user_response.is_active:
            raise AuthenticationError("User account is inactive")

        if not verify_password(password, user_response.hashed_password):
            raise AuthenticationError("Invalid email or password")

        user_domain = UserDomainDTO(
            id=user_response.id,
            email=user_response.email,
            username=user_response.username,
            is_active=user_response.is_active,
        )

        token_data = {"sub": str(user_response.id)}
        access_token = JWTService.create_access_token(token_data)
        refresh_token = JWTService.create_refresh_token(token_data)

        return user_domain, access_token, refresh_token

    async def refresh_access_token(self, refresh_token: str) -> str:
        try:
            payload = JWTService.decode_token(refresh_token, token_type="refresh")
            user_id = UUID(payload.get("sub"))
            user_response = await self.user_repository.get_user_by_id(
                GetUserByIdQuery(user_id=user_id)
            )
            if not user_response or not user_response.is_active:
                raise AuthenticationError("Invalid refresh token")

            token_data = {"sub": str(user_id)}
            return JWTService.create_access_token(token_data)
        except (ValueError, KeyError) as e:
            raise AuthenticationError(f"Invalid refresh token: {str(e)}")

    async def get_current_user(self, user_id: UUID) -> UserDomainDTO:
        user_response = await self.user_repository.get_user_by_id(
            GetUserByIdQuery(user_id=user_id)
        )
        if not user_response:
            raise NotFoundError("User not found")

        return UserDomainDTO(
            id=user_response.id,
            email=user_response.email,
            username=user_response.username,
            is_active=user_response.is_active,
        )

