from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_service_reminder import service_reminder
from app.schemas.schemas import ServiceReminder, ServiceReminderCreate, ServiceReminderUpdate

router = APIRouter()

@router.get('/', response_model=List[ServiceReminder])
async def read_service_reminders(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve ServiceReminders."""
    items = await service_reminder.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=ServiceReminder)
async def create_service_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: ServiceReminderCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new ServiceReminder."""
    item = await service_reminder.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=ServiceReminder)
async def update_service_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: ServiceReminderUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing ServiceReminder."""
    item = await service_reminder.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceReminder not found')
    item = await service_reminder.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=ServiceReminder)
async def read_service_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get ServiceReminder by ID."""
    item = await service_reminder.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceReminder not found')
    return item

@router.delete('/{id}', response_model=ServiceReminder)
async def delete_service_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a ServiceReminder."""
    item = await service_reminder.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceReminder not found')
    item = await service_reminder.remove(db=db, id=id)
    return item
