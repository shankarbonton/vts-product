from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_geofence import geofence
from app.schemas.schemas import Geofence, GeofenceCreate, GeofenceUpdate

router = APIRouter()

@router.get('/', response_model=List[Geofence])
async def read_geofences(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Geofences."""
    items = await geofence.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Geofence)
async def create_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: GeofenceCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Geofence."""
    item = await geofence.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Geofence)
async def update_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: GeofenceUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Geofence."""
    item = await geofence.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Geofence not found')
    item = await geofence.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Geofence)
async def read_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Geofence by ID."""
    item = await geofence.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Geofence not found')
    return item

@router.delete('/{id}', response_model=Geofence)
async def delete_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Geofence."""
    item = await geofence.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Geofence not found')
    item = await geofence.remove(db=db, id=id)
    return item
