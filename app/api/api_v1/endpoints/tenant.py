"""
Tenant management endpoints — superadmin only.
Provides full lifecycle management: create, list, get, update tenants
and provision their isolated databases.
"""
from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.platform import crud as platform_crud
from app.platform.schemas import (
    TenantCreate, TenantOut, TenantUpdate,
    SubscriptionCreate, SubscriptionOut,
)

router = APIRouter()


@router.get("/", response_model=List[TenantOut])
async def list_tenants(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(deps.get_platform_db),
) -> Any:
    """List all tenants (superadmin only)."""
    return await platform_crud.list_tenants(db, skip=skip, limit=limit)


@router.post("/", response_model=TenantOut, status_code=201)
async def create_tenant(
    obj_in: TenantCreate,
    db: AsyncSession = Depends(deps.get_platform_db),
) -> Any:
    """
    Create a new tenant with their dedicated database mapping.
    
    - `db_url`: Full asyncpg connection string for the tenant's operational DB
      e.g. `postgresql+asyncpg://postgres:root@localhost:5432/vts_tenant_acme`
    - `db_name`: Friendly identifier e.g. `vts_tenant_acme`
    """
    tenant = await platform_crud.create_tenant(db, obj_in=obj_in)
    return tenant


@router.get("/{tenant_id}", response_model=TenantOut)
async def get_tenant(
    tenant_id: int,
    db: AsyncSession = Depends(deps.get_platform_db),
) -> Any:
    """Get a tenant by ID."""
    tenant = await platform_crud.get_tenant(db, tenant_id=tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return tenant


@router.patch("/{tenant_id}", response_model=TenantOut)
async def update_tenant(
    tenant_id: int,
    obj_in: TenantUpdate,
    db: AsyncSession = Depends(deps.get_platform_db),
) -> Any:
    """Update tenant details (name, email, active status)."""
    tenant = await platform_crud.get_tenant(db, tenant_id=tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return await platform_crud.update_tenant(db, tenant=tenant, obj_in=obj_in)


@router.post("/{tenant_id}/subscription", response_model=SubscriptionOut, status_code=201)
async def create_subscription(
    tenant_id: int,
    obj_in: SubscriptionCreate,
    db: AsyncSession = Depends(deps.get_platform_db),
) -> Any:
    """Create a subscription plan for a tenant."""
    tenant = await platform_crud.get_tenant(db, tenant_id=tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    obj_in.tenant_id = tenant_id
    return await platform_crud.create_subscription(db, obj_in=obj_in)
