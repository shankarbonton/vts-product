from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle_behavior_event import vehicle_behavior_event
from app.schemas.schemas import VehicleBehaviorEvent, VehicleBehaviorEventCreate, VehicleBehaviorEventUpdate

router = APIRouter()

@router.get('/', response_model=List[VehicleBehaviorEvent])
async def read_vehicle_behavior_events(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve VehicleBehaviorEvents."""
    items = await vehicle_behavior_event.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=VehicleBehaviorEvent)
async def create_vehicle_behavior_event(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehicleBehaviorEventCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new VehicleBehaviorEvent."""
    item = await vehicle_behavior_event.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=VehicleBehaviorEvent)
async def update_vehicle_behavior_event(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehicleBehaviorEventUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing VehicleBehaviorEvent."""
    item = await vehicle_behavior_event.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleBehaviorEvent not found')
    item = await vehicle_behavior_event.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=VehicleBehaviorEvent)
async def read_vehicle_behavior_event(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get VehicleBehaviorEvent by ID."""
    item = await vehicle_behavior_event.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleBehaviorEvent not found')
    return item

@router.delete('/{id}', response_model=VehicleBehaviorEvent)
async def delete_vehicle_behavior_event(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a VehicleBehaviorEvent."""
    item = await vehicle_behavior_event.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleBehaviorEvent not found')
    item = await vehicle_behavior_event.remove(db=db, id=id)
    return item
