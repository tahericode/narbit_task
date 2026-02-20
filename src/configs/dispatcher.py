from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.configs.runtime_config import config
from src.controllers.auth.v1.auth_controller import router as auth_router
from src.controllers.movie.v1.movie_controller import router as movie_router
from src.exceptions import (
    AuthenticationError,
    AuthorizationError,
    ConflictError,
    NotFoundError,
    ValidationError,
)


def create_app() -> FastAPI:
    app = FastAPI(
        title="Movie Watchlist API",
        description="Production-ready REST API for managing movie watchlists",
        version="1.0.0",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"] if config.debug else [],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.state.config = config

    @app.exception_handler(ValidationError)
    async def validation_error_handler(request, exc: ValidationError):
        return JSONResponse(
            status_code=400,
            content={"detail": exc.message, "code": "VALIDATION_ERROR"},
        )

    @app.exception_handler(AuthenticationError)
    async def authentication_error_handler(request, exc: AuthenticationError):
        return JSONResponse(
            status_code=401,
            content={"detail": exc.message, "code": "AUTHENTICATION_ERROR"},
        )

    @app.exception_handler(AuthorizationError)
    async def authorization_error_handler(request, exc: AuthorizationError):
        return JSONResponse(
            status_code=403,
            content={"detail": exc.message, "code": "AUTHORIZATION_ERROR"},
        )

    @app.exception_handler(NotFoundError)
    async def not_found_error_handler(request, exc: NotFoundError):
        return JSONResponse(
            status_code=404,
            content={"detail": exc.message, "code": "NOT_FOUND"},
        )

    @app.exception_handler(ConflictError)
    async def conflict_error_handler(request, exc: ConflictError):
        return JSONResponse(
            status_code=409,
            content={"detail": exc.message, "code": "CONFLICT_ERROR"},
        )

    app.include_router(auth_router, prefix="/api/v1/auth", tags=["Authentication"])
    app.include_router(movie_router, prefix="/api/v1/movies", tags=["Movies"])

    @app.get("/health")
    async def health_check():
        return {"status": "healthy"}

    return app

