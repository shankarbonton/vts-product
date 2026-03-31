from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_permission import permission
from app.schemas.schemas import Permission, PermissionCreate, PermissionUpdate

router = APIRouter()

@router.get('/', response_model=List[Permission])
async def read_permissions(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Permissions."""
    items = await permission.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Permission)
async def create_permission(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: PermissionCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Permission."""
    item = await permission.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Permission)
async def update_permission(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: PermissionUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Permission."""
    item = await permission.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Permission not found')
    item = await permission.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Permission)
async def read_permission(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Permission by ID."""
    item = await permission.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Permission not found')
    return item

@router.delete('/{id}', response_model=Permission)
async def delete_permission(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Permission."""
    item = await permission.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Permission not found')
    item = await permission.remove(db=db, id=id)
    return item
