from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_trip_details import trip_details
from app.schemas.schemas import TripDetails, TripDetailsCreate, TripDetailsUpdate

router = APIRouter()

@router.get('/', response_model=List[TripDetails])
async def read_trip_detailss(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve TripDetailss."""
    items = await trip_details.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=TripDetails)
async def create_trip_details(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: TripDetailsCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new TripDetails."""
    item = await trip_details.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=TripDetails)
async def update_trip_details(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: TripDetailsUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing TripDetails."""
    item = await trip_details.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TripDetails not found')
    item = await trip_details.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=TripDetails)
async def read_trip_details(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get TripDetails by ID."""
    item = await trip_details.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TripDetails not found')
    return item

@router.delete('/{id}', response_model=TripDetails)
async def delete_trip_details(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a TripDetails."""
    item = await trip_details.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TripDetails not found')
    item = await trip_details.remove(db=db, id=id)
    return item
