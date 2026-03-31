from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_plant_geofence import plant_geofence
from app.schemas.schemas import PlantGeofence, PlantGeofenceCreate, PlantGeofenceUpdate

router = APIRouter()

@router.get('/', response_model=List[PlantGeofence])
async def read_plant_geofences(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve PlantGeofences."""
    items = await plant_geofence.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=PlantGeofence)
async def create_plant_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: PlantGeofenceCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new PlantGeofence."""
    item = await plant_geofence.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=PlantGeofence)
async def update_plant_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: PlantGeofenceUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing PlantGeofence."""
    item = await plant_geofence.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='PlantGeofence not found')
    item = await plant_geofence.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=PlantGeofence)
async def read_plant_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get PlantGeofence by ID."""
    item = await plant_geofence.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='PlantGeofence not found')
    return item

@router.delete('/{id}', response_model=PlantGeofence)
async def delete_plant_geofence(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a PlantGeofence."""
    item = await plant_geofence.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='PlantGeofence not found')
    item = await plant_geofence.remove(db=db, id=id)
    return item
