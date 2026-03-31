from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_role_permissions import role_permissions
from app.schemas.schemas import RolePermissions, RolePermissionsCreate, RolePermissionsUpdate

router = APIRouter()

@router.get('/', response_model=List[RolePermissions])
async def read_role_permissionss(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve RolePermissionss."""
    items = await role_permissions.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=RolePermissions)
async def create_role_permissions(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: RolePermissionsCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new RolePermissions."""
    item = await role_permissions.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=RolePermissions)
async def update_role_permissions(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: RolePermissionsUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing RolePermissions."""
    item = await role_permissions.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='RolePermissions not found')
    item = await role_permissions.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=RolePermissions)
async def read_role_permissions(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get RolePermissions by ID."""
    item = await role_permissions.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='RolePermissions not found')
    return item

@router.delete('/{id}', response_model=RolePermissions)
async def delete_role_permissions(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a RolePermissions."""
    item = await role_permissions.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='RolePermissions not found')
    item = await role_permissions.remove(db=db, id=id)
    return item
