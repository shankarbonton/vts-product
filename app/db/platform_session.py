"""
Platform database session — connects to vts_platform (central admin DB).
Used only for tenant resolution, subscription checks, and superadmin operations.
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.core.config import settings

platform_engine = create_async_engine(
    settings.PLATFORM_DATABASE_URL,
    echo=False,
    future=True,
    pool_pre_ping=True,
)

PlatformSessionLocal = async_sessionmaker(
    bind=platform_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

async def get_platform_db():
    async with PlatformSessionLocal() as session:
        yield session
