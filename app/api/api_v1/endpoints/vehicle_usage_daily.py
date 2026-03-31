from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle_usage_daily import vehicle_usage_daily
from app.schemas.schemas import VehicleUsageDaily, VehicleUsageDailyCreate, VehicleUsageDailyUpdate

router = APIRouter()

@router.get('/', response_model=List[VehicleUsageDaily])
async def read_vehicle_usage_dailys(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve VehicleUsageDailys."""
    items = await vehicle_usage_daily.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=VehicleUsageDaily)
async def create_vehicle_usage_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehicleUsageDailyCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new VehicleUsageDaily."""
    item = await vehicle_usage_daily.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=VehicleUsageDaily)
async def update_vehicle_usage_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehicleUsageDailyUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing VehicleUsageDaily."""
    item = await vehicle_usage_daily.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleUsageDaily not found')
    item = await vehicle_usage_daily.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=VehicleUsageDaily)
async def read_vehicle_usage_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get VehicleUsageDaily by ID."""
    item = await vehicle_usage_daily.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleUsageDaily not found')
    return item

@router.delete('/{id}', response_model=VehicleUsageDaily)
async def delete_vehicle_usage_daily(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a VehicleUsageDaily."""
    item = await vehicle_usage_daily.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleUsageDaily not found')
    item = await vehicle_usage_daily.remove(db=db, id=id)
    return item
