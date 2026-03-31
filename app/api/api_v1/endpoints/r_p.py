from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_r_p import r_p
from app.schemas.schemas import RP, RPCreate, RPUpdate

router = APIRouter()

@router.get('/', response_model=List[RP])
async def read_r_ps(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve RPs."""
    items = await r_p.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=RP)
async def create_r_p(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: RPCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new RP."""
    item = await r_p.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=RP)
async def update_r_p(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: RPUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing RP."""
    item = await r_p.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='RP not found')
    item = await r_p.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=RP)
async def read_r_p(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get RP by ID."""
    item = await r_p.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='RP not found')
    return item

@router.delete('/{id}', response_model=RP)
async def delete_r_p(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a RP."""
    item = await r_p.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='RP not found')
    item = await r_p.remove(db=db, id=id)
    return item
