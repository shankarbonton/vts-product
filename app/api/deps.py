"""
FastAPI dependency functions for database sessions and authentication.
Supports both single-DB (fallback) and multi-tenant dynamic DB routing.
"""
from typing import AsyncGenerator, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import AsyncSessionLocal


# ── Fallback single-DB session (used during dev and for non-tenant routes) ──

async def get_db() -> AsyncGenerator:
    async with AsyncSessionLocal() as session:
        yield session


# ── Platform DB session (for tenant management, superadmin operations) ──────

from app.db.platform_session import PlatformSessionLocal

async def get_platform_db() -> AsyncGenerator:
    async with PlatformSessionLocal() as session:
        yield session


# ── Authentication & tenant-aware DB dependency ─────────────────────────────

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from pydantic import ValidationError

from app.core import security
from app.core.config import settings
from app.schemas.schemas import TokenPayload
from app.models.models import User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/users/login"
)


async def get_current_user(
    db: AsyncSession = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> User:
    """Validate JWT and return the current user from their tenant DB."""
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = TokenPayload(**payload)
    except (JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    from app.crud.crud_user import user as user_crud
    db_user = await user_crud.get(db, id=int(token_data.sub))
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


async def get_tenant_db_session(
    token: str = Depends(reusable_oauth2),
    platform_db: AsyncSession = Depends(get_platform_db),
) -> AsyncGenerator:
    """
    Multi-tenant DB dependency.
    Reads tenant_id from JWT → looks up tenant DB URL in vts_platform → yields session.
    Falls back to the default single DB if no tenant_id in token (development mode).
    """
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        tenant_id: Optional[int] = payload.get("tenant_id")
    except JWTError:
        raise HTTPException(status_code=403, detail="Could not validate credentials")

    if tenant_id is None:
        # Development fallback — use default single DB
        async with AsyncSessionLocal() as session:
            yield session
        return

    # Resolve tenant DB URL from platform DB
    from app.platform.crud import get_tenant_db_url
    db_url = await get_tenant_db_url(platform_db, tenant_id=tenant_id)

    if not db_url:
        raise HTTPException(status_code=404, detail=f"No database configured for tenant {tenant_id}")

    # Create/reuse tenant-specific session
    from app.db.tenant_session import get_tenant_session_factory
    factory = get_tenant_session_factory(db_url)
    async with factory() as session:
        yield session
