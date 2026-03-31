"""
Role-Based Access Control (RBAC) dependency.
Uses the existing RolePermissions model to check whether
the authenticated user's role has the required permission
for a given module + action combination.

Usage in endpoint:
    @router.delete("/{id}")
    async def delete_vehicle(
        id: int,
        db: AsyncSession = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_user),
        _: None = Depends(require_permission("vehicles", "delete")),
    ):
"""
from typing import Optional
from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.deps import get_db, get_current_user
from app.models.models import User, RolePermissions, Module, Submodule


# Action → ORM column name mapping
ACTION_COLUMN_MAP = {
    "create": "create_permission",
    "read":   "read_permission",
    "update": "update_permission",
    "delete": "delete_permission",
    "approve": "approval_permission",
}


async def check_permission(
    db: AsyncSession,
    role_id: int,
    module_name: str,
    action: str,
    submodule_name: Optional[str] = None,
) -> bool:
    """
    Check if a given role has permission to perform `action` on `module_name`.
    Optionally scope to a specific submodule.
    """
    col_name = ACTION_COLUMN_MAP.get(action)
    if not col_name:
        return False

    # Look up module ID
    mod_result = await db.execute(
        select(Module.id).filter(Module.module_name == module_name)
    )
    module_row = mod_result.first()
    if not module_row:
        return False
    module_id = module_row[0]

    # Build base query
    query = (
        select(RolePermissions)
        .filter(
            RolePermissions.role_id == role_id,
            RolePermissions.module_id == module_id,
        )
    )

    # Optionally scope to submodule
    if submodule_name:
        sub_result = await db.execute(
            select(Submodule.id).filter(
                Submodule.submodule_name == submodule_name,
                Submodule.module_id == module_id,
            )
        )
        sub_row = sub_result.first()
        if sub_row:
            query = query.filter(RolePermissions.submodule_id == sub_row[0])

    result = await db.execute(query)
    perm = result.scalars().first()
    if not perm:
        return False

    return bool(getattr(perm, col_name, False))


def require_permission(module_name: str, action: str, submodule_name: Optional[str] = None):
    """
    FastAPI dependency factory for RBAC.
    Returns a dependency that raises 403 if the user's role
    doesn't have the required permission.

    Example:
        Depends(require_permission("vehicles", "delete"))
        Depends(require_permission("trips", "create", submodule_name="trip_expense"))
    """
    async def _check(
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user),
    ) -> None:
        has_perm = await check_permission(
            db,
            role_id=current_user.role_id,
            module_name=module_name,
            action=action,
            submodule_name=submodule_name,
        )
        if not has_perm:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Permission denied: '{action}' on module '{module_name}'"
            )
    return _check
