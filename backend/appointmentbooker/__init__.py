"""Application - FastAPI app factory."""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from structlog.stdlib import get_logger

from appointmentbooker.config import get_settings
from appointmentbooker.db import close_db, init_db


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    settings = get_settings()
    logger = get_logger()

    app = FastAPI(
        title=settings.app_name,
        description="AI appointment booking for home services",
        version=settings.app_version,
        docs_url="/docs" if settings.debug else None,
        redoc_url="/redoc" if settings.debug else None,
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Startup / Shutdown
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        logger.info("starting_application", version=settings.app_version)
        await init_db()
        yield
        logger.info("shutting_down")
        await close_db()

    app.router.lifespan_context = lifespan

    # Exception handlers
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.error(
            "unhandled_exception",
            path=request.url.path,
            error=str(exc),
            exc_type=type(exc).__name__,
        )
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    # Include routers
    from appointmentbooker.routers import (
        auth,
        bookings,
        calls,
        health,
        integrations,
        metrics,
        organizations,
        phone_numbers,
        webhooks,
    )

    app.include_router(health.router, tags=["Health"])
    app.include_router(organizations.router, prefix="/api/v1", tags=["Organizations"])
    app.include_router(auth.router, prefix="/api/v1", tags=["Auth"])
    app.include_router(phone_numbers.router, prefix="/api/v1", tags=["Phone Numbers"])
    app.include_router(bookings.router, prefix="/api/v1", tags=["Bookings"])
    app.include_router(calls.router, prefix="/api/v1", tags=["Calls"])
    app.include_router(integrations.router, prefix="/api/v1", tags=["Integrations"])
    app.include_router(metrics.router, prefix="/api/v1", tags=["Metrics"])
    app.include_router(webhooks.router, prefix="/api/v1", tags=["Webhooks"])

    return app


app = create_app()

__all__ = ["app", "create_app"]