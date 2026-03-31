from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle_permit import vehicle_permit
from app.schemas.schemas import VehiclePermit, VehiclePermitCreate, VehiclePermitUpdate

router = APIRouter()

@router.get('/', response_model=List[VehiclePermit])
async def read_vehicle_permits(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve VehiclePermits."""
    items = await vehicle_permit.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=VehiclePermit)
async def create_vehicle_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehiclePermitCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new VehiclePermit."""
    item = await vehicle_permit.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=VehiclePermit)
async def update_vehicle_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehiclePermitUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing VehiclePermit."""
    item = await vehicle_permit.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehiclePermit not found')
    item = await vehicle_permit.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=VehiclePermit)
async def read_vehicle_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get VehiclePermit by ID."""
    item = await vehicle_permit.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehiclePermit not found')
    return item

@router.delete('/{id}', response_model=VehiclePermit)
async def delete_vehicle_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a VehiclePermit."""
    item = await vehicle_permit.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehiclePermit not found')
    item = await vehicle_permit.remove(db=db, id=id)
    return item
