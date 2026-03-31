"""
Platform-level SQLAlchemy models.
Tables live in vts_platform database and are managed by superadmin only.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.platform_base import PlatformBase


class Tenant(PlatformBase):
    """One row per customer/company using the SaaS platform."""
    __tablename__ = "tenants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    subdomain = Column(String(100), unique=True, nullable=False, index=True)
    contact_email = Column(String(200), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, onupdate=func.now())

    db_mapping = relationship("TenantDBMap", back_populates="tenant", uselist=False)
    subscription = relationship("Subscription", back_populates="tenant", uselist=False)


class TenantDBMap(PlatformBase):
    """Maps each tenant to their isolated operational database URL."""
    __tablename__ = "tenant_db_map"

    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), unique=True, nullable=False)
    db_url = Column(Text, nullable=False)          # e.g. postgresql+asyncpg://...vts_tenant_001
    db_name = Column(String(100), nullable=False)  # e.g. vts_tenant_001
    created_at = Column(DateTime, server_default=func.now())

    tenant = relationship("Tenant", back_populates="db_mapping")


class Subscription(PlatformBase):
    """Tracks the plan and billing status for each tenant."""
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), unique=True, nullable=False)
    plan = Column(String(50), nullable=False, default="basic")  # basic | pro | enterprise
    max_vehicles = Column(Integer, default=10)
    is_active = Column(Boolean, default=True, nullable=False)
    valid_until = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())

    tenant = relationship("Tenant", back_populates="subscription")
