"""Database connection and session management."""
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool
from typing_extensions import Self

from appointmentbooker.config import get_settings
from appointmentbooker.models import Base

settings = get_settings()


class DatabaseManager:
    """Database connection manager."""

    def __init__(self) -> None:
        self.engine = create_async_engine(
            settings.database_url,
            echo=settings.database_echo,
            poolclass=NullPool if settings.is_development else None,
            pool_size=settings.database_pool_size if not settings.is_development else 5,
            max_overflow=10 if not settings.is_development else 5,
        )
        self.session_factory = async_sessionmaker(
            self.engine,
            class_=AsyncSession,
            expire_on_commit=False,
            autoflush=False,
        )

    async def init_db(self) -> None:
        """Initialize database schema."""
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def close(self) -> None:
        """Close database connections."""
        await self.engine.dispose()

    @asynccontextmanager
    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        """Get database session."""
        async with self.session_factory() as session:
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise
            finally:
                await session.close()

    async def get_session(self) -> AsyncSession:
        """Get a new session (use in dependencies)."""
        return self.session_factory()


# Global database manager instance
db = DatabaseManager()


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Dependency for FastAPI endpoints."""
    async with db.session() as session:
        yield session


async def init_db() -> None:
    """Initialize database on startup."""
    await db.init_db()


async def close_db() -> None:
    """Close database on shutdown."""
    await db.close()