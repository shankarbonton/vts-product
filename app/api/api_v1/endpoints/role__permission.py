from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_role__permission import role__permission
from app.schemas.schemas import Role_Permission, Role_PermissionCreate, Role_PermissionUpdate

router = APIRouter()

@router.get('/', response_model=List[Role_Permission])
async def read_role__permissions(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Role_Permissions."""
    items = await role__permission.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Role_Permission)
async def create_role__permission(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: Role_PermissionCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Role_Permission."""
    item = await role__permission.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Role_Permission)
async def update_role__permission(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: Role_PermissionUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Role_Permission."""
    item = await role__permission.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Role_Permission not found')
    item = await role__permission.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Role_Permission)
async def read_role__permission(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Role_Permission by ID."""
    item = await role__permission.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Role_Permission not found')
    return item

@router.delete('/{id}', response_model=Role_Permission)
async def delete_role__permission(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Role_Permission."""
    item = await role__permission.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Role_Permission not found')
    item = await role__permission.remove(db=db, id=id)
    return item
