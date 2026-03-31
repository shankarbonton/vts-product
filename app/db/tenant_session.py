"""
Tenant database session factory.
Dynamically creates and caches async engines per tenant DB URL.
One connection pool per tenant — no new pool per request.
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from typing import Dict

# Engine cache: db_url -> engine (shared across requests)
_tenant_engines: Dict[str, any] = {}
_tenant_sessionmakers: Dict[str, any] = {}


def get_tenant_session_factory(db_url: str) -> async_sessionmaker:
    """
    Returns a cached session factory for the given tenant DB URL.
    Creates a new engine+pool if this URL is seen for the first time.
    """
    if db_url not in _tenant_sessionmakers:
        engine = create_async_engine(
            db_url,
            echo=False,
            future=True,
            pool_pre_ping=True,
            pool_size=5,
            max_overflow=10,
        )
        _tenant_engines[db_url] = engine
        _tenant_sessionmakers[db_url] = async_sessionmaker(
            bind=engine,
            class_=AsyncSession,
            expire_on_commit=False,
            autocommit=False,
            autoflush=False,
        )
    return _tenant_sessionmakers[db_url]


async def get_tenant_db(db_url: str):
    """Yields an async session for the given tenant database URL."""
    factory = get_tenant_session_factory(db_url)
    async with factory() as session:
        yield session
