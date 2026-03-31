from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_service_detail import service_detail
from app.schemas.schemas import ServiceDetail, ServiceDetailCreate, ServiceDetailUpdate

router = APIRouter()

@router.get('/', response_model=List[ServiceDetail])
async def read_service_details(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve ServiceDetails."""
    items = await service_detail.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=ServiceDetail)
async def create_service_detail(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: ServiceDetailCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new ServiceDetail."""
    item = await service_detail.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=ServiceDetail)
async def update_service_detail(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: ServiceDetailUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing ServiceDetail."""
    item = await service_detail.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceDetail not found')
    item = await service_detail.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=ServiceDetail)
async def read_service_detail(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get ServiceDetail by ID."""
    item = await service_detail.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceDetail not found')
    return item

@router.delete('/{id}', response_model=ServiceDetail)
async def delete_service_detail(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a ServiceDetail."""
    item = await service_detail.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='ServiceDetail not found')
    item = await service_detail.remove(db=db, id=id)
    return item
