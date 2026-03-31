from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_service_entry import service_entry
from app.schemas.schemas import ServiceEntry, ServiceEntryCreate, ServiceEntryUpdate

router = APIRouter()

@router.get('/', response_model=List[ServiceEntry])
async def read_service_entrys(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve ServiceEntrys."""
    items = await service_entry.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=ServiceEntry)
async def create_service_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: ServiceEntryCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new ServiceEntry."""
    item = await service_entry.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=ServiceEntry)
async def update_service_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: ServiceEntryUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing ServiceEntry."""
    item = await service_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceEntry not found')
    item = await service_entry.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=ServiceEntry)
async def read_service_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get ServiceEntry by ID."""
    item = await service_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceEntry not found')
    return item

@router.delete('/{id}', response_model=ServiceEntry)
async def delete_service_entry(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a ServiceEntry."""
    item = await service_entry.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceEntry not found')
    item = await service_entry.remove(db=db, id=id)
    return item
