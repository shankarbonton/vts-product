from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_fuel_events import fuel_events
from app.schemas.schemas import FuelEvents, FuelEventsCreate, FuelEventsUpdate

router = APIRouter()

@router.get('/', response_model=List[FuelEvents])
async def read_fuel_eventss(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve FuelEventss."""
    items = await fuel_events.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=FuelEvents)
async def create_fuel_events(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: FuelEventsCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new FuelEvents."""
    item = await fuel_events.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=FuelEvents)
async def update_fuel_events(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: FuelEventsUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing FuelEvents."""
    item = await fuel_events.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelEvents not found')
    item = await fuel_events.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=FuelEvents)
async def read_fuel_events(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get FuelEvents by ID."""
    item = await fuel_events.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelEvents not found')
    return item

@router.delete('/{id}', response_model=FuelEvents)
async def delete_fuel_events(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a FuelEvents."""
    item = await fuel_events.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelEvents not found')
    item = await fuel_events.remove(db=db, id=id)
    return item
