from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_tracking_data import tracking_data
from app.schemas.schemas import TrackingData, TrackingDataCreate, TrackingDataUpdate

router = APIRouter()

@router.get('/', response_model=List[TrackingData])
async def read_tracking_datas(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve TrackingDatas."""
    items = await tracking_data.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=TrackingData)
async def create_tracking_data(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: TrackingDataCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new TrackingData."""
    item = await tracking_data.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=TrackingData)
async def update_tracking_data(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: TrackingDataUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing TrackingData."""
    item = await tracking_data.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TrackingData not found')
    item = await tracking_data.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=TrackingData)
async def read_tracking_data(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get TrackingData by ID."""
    item = await tracking_data.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TrackingData not found')
    return item

@router.delete('/{id}', response_model=TrackingData)
async def delete_tracking_data(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a TrackingData."""
    item = await tracking_data.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TrackingData not found')
    item = await tracking_data.remove(db=db, id=id)
    return item
