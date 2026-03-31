from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_device import device
from app.schemas.schemas import Device, DeviceCreate, DeviceUpdate

router = APIRouter()

@router.get('/', response_model=List[Device])
async def read_devices(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Devices."""
    items = await device.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Device)
async def create_device(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: DeviceCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Device."""
    item = await device.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Device)
async def update_device(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: DeviceUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Device."""
    item = await device.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Device not found')
    item = await device.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Device)
async def read_device(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Device by ID."""
    item = await device.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Device not found')
    return item

@router.delete('/{id}', response_model=Device)
async def delete_device(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Device."""
    item = await device.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Device not found')
    item = await device.remove(db=db, id=id)
    return item
