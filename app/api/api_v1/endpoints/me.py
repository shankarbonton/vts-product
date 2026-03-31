"""
/me endpoint — returns the currently authenticated user's profile.
Mobile-friendly: returns role name, company, and permissions summary.
"""
from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

from app.api import deps
from app.models.models import User, Role, Company, RolePermissions, Module
from app.schemas.schemas import User as UserSchema

router = APIRouter()


class UserProfile(BaseModel):
    user_id: int
    username: str
    contact_number: str
    company_id: int
    company_name: Optional[str] = None
    role_id: int
    role_name: Optional[str] = None
    last_active: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)


@router.get("/me", response_model=UserProfile, summary="Get current user profile")
async def get_me(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Returns the currently authenticated user's profile including:
    - Role name
    - Company name
    - Contact details
    Mobile apps should call this after login to initialize the user session.
    """
    # Load role name
    role_name = None
    if current_user.role_id:
        result = await db.execute(select(Role).filter(Role.role_id == current_user.role_id))
        role = result.scalars().first()
        role_name = role.role_name if role else None

    # Load company name
    company_name = None
    if current_user.company_id:
        result = await db.execute(select(Company).filter(Company.company_id == current_user.company_id))
        company = result.scalars().first()
        company_name = company.name if company else None

    return UserProfile(
        user_id=current_user.user_id,
        username=current_user.username,
        contact_number=current_user.contact_number,
        company_id=current_user.company_id,
        company_name=company_name,
        role_id=current_user.role_id,
        role_name=role_name,
        last_active=current_user.last_active,
    )


@router.get("/me/permissions", summary="Get current user's module permissions")
async def get_my_permissions(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Returns a full permission map for the current user's role.
    Mobile apps use this to show/hide UI elements based on access.
    Format: { "module_name": { "create": bool, "read": bool, "update": bool, "delete": bool } }
    """
    result = await db.execute(
        select(RolePermissions, Module.module_name)
        .join(Module, Module.id == RolePermissions.module_id)
        .filter(RolePermissions.role_id == current_user.role_id)
    )
    rows = result.all()

    permissions: dict = {}
    for rp, module_name in rows:
        permissions[module_name] = {
            "create": bool(rp.create_permission),
            "read": bool(rp.read_permission),
            "update": bool(rp.update_permission),
            "delete": bool(rp.delete_permission),
            "approve": bool(rp.approval_permission),
        }

    return {"role_id": current_user.role_id, "permissions": permissions}
