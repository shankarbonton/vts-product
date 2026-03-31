"""
Platform-level CRUD functions.
Handles tenant resolution, DB URL lookup, and tenant lifecycle management.
"""
from typing import Optional
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.platform.models import Tenant, TenantDBMap, Subscription
from app.platform.schemas import TenantCreate, TenantUpdate, SubscriptionCreate


# ── Tenant ──────────────────────────────────────────────────────────────────

async def get_tenant(db: AsyncSession, tenant_id: int) -> Optional[Tenant]:
    result = await db.execute(
        select(Tenant)
        .options(selectinload(Tenant.db_mapping), selectinload(Tenant.subscription))
        .filter(Tenant.id == tenant_id)
    )
    return result.scalars().first()


async def get_tenant_by_subdomain(db: AsyncSession, subdomain: str) -> Optional[Tenant]:
    result = await db.execute(
        select(Tenant)
        .options(selectinload(Tenant.db_mapping))
        .filter(Tenant.subdomain == subdomain)
    )
    return result.scalars().first()


async def get_tenant_db_url(db: AsyncSession, tenant_id: int) -> Optional[str]:
    """Returns the asyncpg DB URL for a given tenant_id. Used in request routing."""
    result = await db.execute(
        select(TenantDBMap.db_url).filter(TenantDBMap.tenant_id == tenant_id)
    )
    row = result.first()
    return row[0] if row else None


async def create_tenant(db: AsyncSession, obj_in: TenantCreate) -> Tenant:
    tenant = Tenant(
        name=obj_in.name,
        subdomain=obj_in.subdomain,
        contact_email=obj_in.contact_email,
    )
    db.add(tenant)
    await db.flush()  # Get tenant.id before committing

    db_map = TenantDBMap(
        tenant_id=tenant.id,
        db_url=obj_in.db_url,
        db_name=obj_in.db_name,
    )
    db.add(db_map)
    await db.commit()
    await db.refresh(tenant)
    return tenant


async def update_tenant(db: AsyncSession, tenant: Tenant, obj_in: TenantUpdate) -> Tenant:
    update_data = obj_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(tenant, field, value)
    db.add(tenant)
    await db.commit()
    await db.refresh(tenant)
    return tenant


async def list_tenants(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(Tenant).offset(skip).limit(limit))
    return result.scalars().all()


# ── Subscription ─────────────────────────────────────────────────────────────

async def create_subscription(db: AsyncSession, obj_in: SubscriptionCreate) -> Subscription:
    sub = Subscription(**obj_in.model_dump())
    db.add(sub)
    await db.commit()
    await db.refresh(sub)
    return sub
