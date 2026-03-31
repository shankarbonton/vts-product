from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_overspeed import overspeed
from app.schemas.schemas import Overspeed, OverspeedCreate, OverspeedUpdate

router = APIRouter()

@router.get('/', response_model=List[Overspeed])
async def read_overspeeds(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Overspeeds."""
    items = await overspeed.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Overspeed)
async def create_overspeed(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: OverspeedCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Overspeed."""
    item = await overspeed.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Overspeed)
async def update_overspeed(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: OverspeedUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Overspeed."""
    item = await overspeed.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Overspeed not found')
    item = await overspeed.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Overspeed)
async def read_overspeed(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Overspeed by ID."""
    item = await overspeed.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Overspeed not found')
    return item

@router.delete('/{id}', response_model=Overspeed)
async def delete_overspeed(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Overspeed."""
    item = await overspeed.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Overspeed not found')
    item = await overspeed.remove(db=db, id=id)
    return item
