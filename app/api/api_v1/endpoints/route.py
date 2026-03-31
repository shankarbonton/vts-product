from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_route import route
from app.schemas.schemas import Route, RouteCreate, RouteUpdate

router = APIRouter()

@router.get('/', response_model=List[Route])
async def read_routes(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Routes."""
    items = await route.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Route)
async def create_route(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: RouteCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Route."""
    item = await route.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Route)
async def update_route(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: RouteUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Route."""
    item = await route.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Route not found')
    item = await route.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Route)
async def read_route(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Route by ID."""
    item = await route.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Route not found')
    return item

@router.delete('/{id}', response_model=Route)
async def delete_route(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Route."""
    item = await route.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Route not found')
    item = await route.remove(db=db, id=id)
    return item
