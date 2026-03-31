from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_log import log
from app.schemas.schemas import Log, LogCreate, LogUpdate

router = APIRouter()

@router.get('/', response_model=List[Log])
async def read_logs(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Logs."""
    items = await log.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Log)
async def create_log(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: LogCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Log."""
    item = await log.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Log)
async def update_log(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: LogUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Log."""
    item = await log.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Log not found')
    item = await log.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Log)
async def read_log(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Log by ID."""
    item = await log.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Log not found')
    return item

@router.delete('/{id}', response_model=Log)
async def delete_log(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Log."""
    item = await log.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Log not found')
    item = await log.remove(db=db, id=id)
    return item
