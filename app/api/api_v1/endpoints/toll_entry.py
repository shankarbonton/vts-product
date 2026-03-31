from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_toll_entry import toll_entry
from app.schemas.schemas import TollEntry, TollEntryCreate, TollEntryUpdate

router = APIRouter()

@router.get('/', response_model=List[TollEntry])
async def read_toll_entrys(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve TollEntrys."""
    items = await toll_entry.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=TollEntry)
async def create_toll_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: TollEntryCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new TollEntry."""
    item = await toll_entry.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=TollEntry)
async def update_toll_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: TollEntryUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing TollEntry."""
    item = await toll_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TollEntry not found')
    item = await toll_entry.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=TollEntry)
async def read_toll_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get TollEntry by ID."""
    item = await toll_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TollEntry not found')
    return item

@router.delete('/{id}', response_model=TollEntry)
async def delete_toll_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a TollEntry."""
    item = await toll_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TollEntry not found')
    item = await toll_entry.remove(db=db, id=id)
    return item
