from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_alert_read_status import alert_read_status
from app.schemas.schemas import AlertReadStatus, AlertReadStatusCreate, AlertReadStatusUpdate

router = APIRouter()

@router.get('/', response_model=List[AlertReadStatus])
async def read_alert_read_statuss(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve AlertReadStatuss."""
    items = await alert_read_status.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=AlertReadStatus)
async def create_alert_read_status(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: AlertReadStatusCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new AlertReadStatus."""
    item = await alert_read_status.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=AlertReadStatus)
async def update_alert_read_status(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: AlertReadStatusUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing AlertReadStatus."""
    item = await alert_read_status.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='AlertReadStatus not found')
    item = await alert_read_status.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=AlertReadStatus)
async def read_alert_read_status(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get AlertReadStatus by ID."""
    item = await alert_read_status.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='AlertReadStatus not found')
    return item

@router.delete('/{id}', response_model=AlertReadStatus)
async def delete_alert_read_status(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a AlertReadStatus."""
    item = await alert_read_status.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='AlertReadStatus not found')
    item = await alert_read_status.remove(db=db, id=id)
    return item
