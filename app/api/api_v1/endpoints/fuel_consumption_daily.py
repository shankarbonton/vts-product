from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_fuel_consumption_daily import fuel_consumption_daily
from app.schemas.schemas import FuelConsumptionDaily, FuelConsumptionDailyCreate, FuelConsumptionDailyUpdate

router = APIRouter()

@router.get('/', response_model=List[FuelConsumptionDaily])
async def read_fuel_consumption_dailys(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve FuelConsumptionDailys."""
    items = await fuel_consumption_daily.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=FuelConsumptionDaily)
async def create_fuel_consumption_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: FuelConsumptionDailyCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new FuelConsumptionDaily."""
    item = await fuel_consumption_daily.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=FuelConsumptionDaily)
async def update_fuel_consumption_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: FuelConsumptionDailyUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing FuelConsumptionDaily."""
    item = await fuel_consumption_daily.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelConsumptionDaily not found')
    item = await fuel_consumption_daily.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=FuelConsumptionDaily)
async def read_fuel_consumption_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get FuelConsumptionDaily by ID."""
    item = await fuel_consumption_daily.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelConsumptionDaily not found')
    return item

@router.delete('/{id}', response_model=FuelConsumptionDaily)
async def delete_fuel_consumption_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a FuelConsumptionDaily."""
    item = await fuel_consumption_daily.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='FuelConsumptionDaily not found')
    item = await fuel_consumption_daily.remove(db=db, id=id)
    return item
