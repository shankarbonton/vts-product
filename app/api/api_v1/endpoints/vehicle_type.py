from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle_type import vehicle_type
from app.schemas.schemas import VehicleType, VehicleTypeCreate, VehicleTypeUpdate

router = APIRouter()

@router.get('/', response_model=List[VehicleType])
async def read_vehicle_types(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve VehicleTypes."""
    items = await vehicle_type.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=VehicleType)
async def create_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehicleTypeCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new VehicleType."""
    item = await vehicle_type.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=VehicleType)
async def update_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehicleTypeUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing VehicleType."""
    item = await vehicle_type.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleType not found')
    item = await vehicle_type.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=VehicleType)
async def read_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get VehicleType by ID."""
    item = await vehicle_type.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleType not found')
    return item

@router.delete('/{id}', response_model=VehicleType)
async def delete_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a VehicleType."""
    item = await vehicle_type.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleType not found')
    item = await vehicle_type.remove(db=db, id=id)
    return item
