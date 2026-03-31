from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_component import component
from app.schemas.schemas import Component, ComponentCreate, ComponentUpdate

router = APIRouter()

@router.get('/', response_model=List[Component])
async def read_components(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Components."""
    items = await component.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Component)
async def create_component(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: ComponentCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Component."""
    item = await component.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Component)
async def update_component(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: ComponentUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Component."""
    item = await component.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Component not found')
    item = await component.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Component)
async def read_component(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Component by ID."""
    item = await component.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Component not found')
    return item

@router.delete('/{id}', response_model=Component)
async def delete_component(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Component."""
    item = await component.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Component not found')
    item = await component.remove(db=db, id=id)
    return item
