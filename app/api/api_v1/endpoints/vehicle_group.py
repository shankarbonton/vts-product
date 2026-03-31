from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle_group import vehicle_group
from app.schemas.schemas import VehicleGroup, VehicleGroupCreate, VehicleGroupUpdate

router = APIRouter()

@router.get('/', response_model=List[VehicleGroup])
async def read_vehicle_groups(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve VehicleGroups."""
    items = await vehicle_group.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=VehicleGroup)
async def create_vehicle_group(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehicleGroupCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new VehicleGroup."""
    item = await vehicle_group.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=VehicleGroup)
async def update_vehicle_group(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehicleGroupUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing VehicleGroup."""
    item = await vehicle_group.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleGroup not found')
    item = await vehicle_group.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=VehicleGroup)
async def read_vehicle_group(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get VehicleGroup by ID."""
    item = await vehicle_group.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleGroup not found')
    return item

@router.delete('/{id}', response_model=VehicleGroup)
async def delete_vehicle_group(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a VehicleGroup."""
    item = await vehicle_group.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleGroup not found')
    item = await vehicle_group.remove(db=db, id=id)
    return item
