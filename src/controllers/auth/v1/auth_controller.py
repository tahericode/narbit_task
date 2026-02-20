"""Authentication controller."""
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status

from src.configs.containers import get_auth_logic
from src.logics.auth.auth_logic import AuthLogic
from src.models.dtos.auth.domain.v1.auth_domain_dto import (
    RegisterUserDomainDTO,
)
from src.utils.dependencies import get_current_user_id
from src.controllers.auth.v1.auth_rest_dto import (
    LoginRequest,
    RefreshTokenRequest,
    RefreshTokenResponse,
    RegisterRequest,
    TokenResponse,
    UserResponse as UserResponseDTO,
)

router = APIRouter()


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponseDTO)
async def register(
    request: RegisterRequest,
    auth_logic: Annotated[AuthLogic, Depends(get_auth_logic)],
):
    """Register a new user."""
    user_domain = await auth_logic.register_user(
        RegisterUserDomainDTO(
            email=request.email,
            username=request.username,
            password=request.password,
        )
    )
    return UserResponseDTO(
        id=str(user_domain.id),
        email=user_domain.email,
        username=user_domain.username,
        is_active=user_domain.is_active,
    )


@router.post("/login", response_model=TokenResponse)
async def login(
    request: LoginRequest,
    auth_logic: Annotated[AuthLogic, Depends(get_auth_logic)],
):
    """Login and get access/refresh tokens."""
    user_domain, access_token, refresh_token = await auth_logic.authenticate_user(
        request.email, request.password
    )
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
    )


@router.post("/refresh", response_model=RefreshTokenResponse)
async def refresh_token(
    request: RefreshTokenRequest,
    auth_logic: Annotated[AuthLogic, Depends(get_auth_logic)],
):
    """Refresh access token."""
    access_token = await auth_logic.refresh_access_token(request.refresh_token)
    return RefreshTokenResponse(access_token=access_token, token_type="bearer")


@router.get("/me", response_model=UserResponseDTO)
async def get_current_user(
    user_id: Annotated[UUID, Depends(get_current_user_id)],
    auth_logic: Annotated[AuthLogic, Depends(get_auth_logic)],
):
    """Get current user information."""
    user_domain = await auth_logic.get_current_user(user_id)
    return UserResponseDTO(
        id=str(user_domain.id),
        email=user_domain.email,
        username=user_domain.username,
        is_active=user_domain.is_active,
    )

