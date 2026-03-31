"""
Pydantic schemas for platform-level resources (Tenant, Subscription).
Used by the superadmin API layer only.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


# ── Tenant ─────────────────────────────────────────────────────────────────

class TenantBase(BaseModel):
    name: str
    subdomain: str
    contact_email: str
    is_active: bool = True

class TenantCreate(TenantBase):
    db_url: str   # Full asyncpg URL for the tenant's operational DB
    db_name: str  # Friendly name e.g. vts_tenant_001

class TenantUpdate(BaseModel):
    name: Optional[str] = None
    contact_email: Optional[str] = None
    is_active: Optional[bool] = None

class TenantOut(TenantBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


# ── TenantDBMap ─────────────────────────────────────────────────────────────

class TenantDBMapOut(BaseModel):
    id: int
    tenant_id: int
    db_name: str
    model_config = ConfigDict(from_attributes=True)


# ── Subscription ────────────────────────────────────────────────────────────

class SubscriptionBase(BaseModel):
    plan: str = "basic"
    max_vehicles: int = 10
    is_active: bool = True
    valid_until: Optional[datetime] = None

class SubscriptionCreate(SubscriptionBase):
    tenant_id: int

class SubscriptionUpdate(BaseModel):
    plan: Optional[str] = None
    max_vehicles: Optional[int] = None
    is_active: Optional[bool] = None
    valid_until: Optional[datetime] = None

class SubscriptionOut(SubscriptionBase):
    id: int
    tenant_id: int
    model_config = ConfigDict(from_attributes=True)
