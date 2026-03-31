from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_module import module
from app.schemas.schemas import Module, ModuleCreate, ModuleUpdate

router = APIRouter()

@router.get('/', response_model=List[Module])
async def read_modules(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Modules."""
    items = await module.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Module)
async def create_module(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: ModuleCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Module."""
    item = await module.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Module)
async def update_module(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: ModuleUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Module."""
    item = await module.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Module not found')
    item = await module.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Module)
async def read_module(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Module by ID."""
    item = await module.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Module not found')
    return item

@router.delete('/{id}', response_model=Module)
async def delete_module(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Module."""
    item = await module.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Module not found')
    item = await module.remove(db=db, id=id)
    return item
