from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_location import location
from app.schemas.schemas import Location, LocationCreate, LocationUpdate

router = APIRouter()

@router.get('/', response_model=List[Location])
async def read_locations(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Locations."""
    items = await location.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Location)
async def create_location(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: LocationCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Location."""
    item = await location.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Location)
async def update_location(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: LocationUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Location."""
    item = await location.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Location not found')
    item = await location.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Location)
async def read_location(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Location by ID."""
    item = await location.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Location not found')
    return item

@router.delete('/{id}', response_model=Location)
async def delete_location(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Location."""
    item = await location.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Location not found')
    item = await location.remove(db=db, id=id)
    return item
