from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_fuel_entry import fuel_entry
from app.schemas.schemas import FuelEntry, FuelEntryCreate, FuelEntryUpdate

router = APIRouter()

@router.get('/', response_model=List[FuelEntry])
async def read_fuel_entrys(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve FuelEntrys."""
    items = await fuel_entry.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=FuelEntry)
async def create_fuel_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: FuelEntryCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new FuelEntry."""
    item = await fuel_entry.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=FuelEntry)
async def update_fuel_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: FuelEntryUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing FuelEntry."""
    item = await fuel_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelEntry not found')
    item = await fuel_entry.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=FuelEntry)
async def read_fuel_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get FuelEntry by ID."""
    item = await fuel_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelEntry not found')
    return item

@router.delete('/{id}', response_model=FuelEntry)
async def delete_fuel_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a FuelEntry."""
    item = await fuel_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelEntry not found')
    item = await fuel_entry.remove(db=db, id=id)
    return item
