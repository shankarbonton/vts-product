from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_submodule import submodule
from app.schemas.schemas import Submodule, SubmoduleCreate, SubmoduleUpdate

router = APIRouter()

@router.get('/', response_model=List[Submodule])
async def read_submodules(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Submodules."""
    items = await submodule.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Submodule)
async def create_submodule(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: SubmoduleCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Submodule."""
    item = await submodule.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Submodule)
async def update_submodule(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: SubmoduleUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Submodule."""
    item = await submodule.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Submodule not found')
    item = await submodule.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Submodule)
async def read_submodule(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Submodule by ID."""
    item = await submodule.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Submodule not found')
    return item

@router.delete('/{id}', response_model=Submodule)
async def delete_submodule(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Submodule."""
    item = await submodule.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Submodule not found')
    item = await submodule.remove(db=db, id=id)
    return item
