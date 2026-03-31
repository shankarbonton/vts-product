from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle_status import vehicle_status
from app.schemas.schemas import VehicleStatus, VehicleStatusCreate, VehicleStatusUpdate

router = APIRouter()

@router.get('/', response_model=List[VehicleStatus])
async def read_vehicle_statuss(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve VehicleStatuss."""
    items = await vehicle_status.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=VehicleStatus)
async def create_vehicle_status(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehicleStatusCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new VehicleStatus."""
    item = await vehicle_status.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=VehicleStatus)
async def update_vehicle_status(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehicleStatusUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing VehicleStatus."""
    item = await vehicle_status.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleStatus not found')
    item = await vehicle_status.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=VehicleStatus)
async def read_vehicle_status(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get VehicleStatus by ID."""
    item = await vehicle_status.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleStatus not found')
    return item

@router.delete('/{id}', response_model=VehicleStatus)
async def delete_vehicle_status(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a VehicleStatus."""
    item = await vehicle_status.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleStatus not found')
    item = await vehicle_status.remove(db=db, id=id)
    return item
