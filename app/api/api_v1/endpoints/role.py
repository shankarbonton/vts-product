from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_role import role
from app.schemas.schemas import Role, RoleCreate, RoleUpdate

router = APIRouter()

@router.get('/', response_model=List[Role])
async def read_roles(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Roles."""
    items = await role.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Role)
async def create_role(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: RoleCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Role."""
    item = await role.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Role)
async def update_role(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: RoleUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Role."""
    item = await role.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Role not found')
    item = await role.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Role)
async def read_role(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Role by ID."""
    item = await role.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Role not found')
    return item

@router.delete('/{id}', response_model=Role)
async def delete_role(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Role."""
    item = await role.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Role not found')
    item = await role.remove(db=db, id=id)
    return item
