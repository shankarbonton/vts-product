from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_permit import permit
from app.schemas.schemas import Permit, PermitCreate, PermitUpdate

router = APIRouter()

@router.get('/', response_model=List[Permit])
async def read_permits(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Permits."""
    items = await permit.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Permit)
async def create_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: PermitCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Permit."""
    item = await permit.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Permit)
async def update_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: PermitUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Permit."""
    item = await permit.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Permit not found')
    item = await permit.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Permit)
async def read_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Permit by ID."""
    item = await permit.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Permit not found')
    return item

@router.delete('/{id}', response_model=Permit)
async def delete_permit(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Permit."""
    item = await permit.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Permit not found')
    item = await permit.remove(db=db, id=id)
    return item
