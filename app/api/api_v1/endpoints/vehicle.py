from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle import vehicle
from app.schemas.schemas import Vehicle, VehicleCreate, VehicleUpdate

router = APIRouter()

@router.get('/', response_model=List[Vehicle])
async def read_vehicles(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Vehicles."""
    items = await vehicle.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Vehicle)
async def create_vehicle(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehicleCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Vehicle."""
    item = await vehicle.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Vehicle)
async def update_vehicle(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehicleUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Vehicle."""
    item = await vehicle.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Vehicle not found')
    item = await vehicle.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Vehicle)
async def read_vehicle(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Vehicle by ID."""
    item = await vehicle.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Vehicle not found')
    return item

@router.delete('/{id}', response_model=Vehicle)
async def delete_vehicle(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Vehicle."""
    item = await vehicle.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Vehicle not found')
    item = await vehicle.remove(db=db, id=id)
    return item
