from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_document_reminder import document_reminder
from app.schemas.schemas import DocumentReminder, DocumentReminderCreate, DocumentReminderUpdate

router = APIRouter()

@router.get('/', response_model=List[DocumentReminder])
async def read_document_reminders(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve DocumentReminders."""
    items = await document_reminder.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=DocumentReminder)
async def create_document_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: DocumentReminderCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new DocumentReminder."""
    item = await document_reminder.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=DocumentReminder)
async def update_document_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: DocumentReminderUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing DocumentReminder."""
    item = await document_reminder.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='DocumentReminder not found')
    item = await document_reminder.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=DocumentReminder)
async def read_document_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get DocumentReminder by ID."""
    item = await document_reminder.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='DocumentReminder not found')
    return item

@router.delete('/{id}', response_model=DocumentReminder)
async def delete_document_reminder(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a DocumentReminder."""
    item = await document_reminder.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='DocumentReminder not found')
    item = await document_reminder.remove(db=db, id=id)
    return item
