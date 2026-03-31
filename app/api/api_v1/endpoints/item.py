from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, models
from app.api import deps
from app.crud.crud_item import item
from app.schemas.schemas import Item, ItemCreate, ItemUpdate

router = APIRouter()

@router.get('/', response_model=List[Item])
async def read_items(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """Retrieve Items."""
    items = await item.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Item)
async def create_item(
    *, db: AsyncSession = Depends(deps.get_db), item_in: ItemCreate
) -> Any:
    """Create new Item."""
    item = await item.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Item)
async def update_item(
    *, db: AsyncSession = Depends(deps.get_db), id: int, item_in: ItemUpdate
) -> Any:
    """Update an existing Item."""
    item = await item.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Item not found')
    item = await item.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Item)
async def read_item(
    *, db: AsyncSession = Depends(deps.get_db), id: int
) -> Any:
    """Get Item by ID."""
    item = await item.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Item not found')
    return item

@router.delete('/{id}', response_model=Item)
async def delete_item(
    *, db: AsyncSession = Depends(deps.get_db), id: int
) -> Any:
    """Delete a Item."""
    item = await item.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Item not found')
    item = await item.remove(db=db, id=id)
    return item
