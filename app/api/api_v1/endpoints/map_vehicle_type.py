from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_map_vehicle_type import map_vehicle_type
from app.schemas.schemas import MapVehicleType, MapVehicleTypeCreate, MapVehicleTypeUpdate

router = APIRouter()

@router.get('/', response_model=List[MapVehicleType])
async def read_map_vehicle_types(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve MapVehicleTypes."""
    items = await map_vehicle_type.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=MapVehicleType)
async def create_map_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: MapVehicleTypeCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new MapVehicleType."""
    item = await map_vehicle_type.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=MapVehicleType)
async def update_map_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: MapVehicleTypeUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing MapVehicleType."""
    item = await map_vehicle_type.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='MapVehicleType not found')
    item = await map_vehicle_type.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=MapVehicleType)
async def read_map_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get MapVehicleType by ID."""
    item = await map_vehicle_type.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='MapVehicleType not found')
    return item

@router.delete('/{id}', response_model=MapVehicleType)
async def delete_map_vehicle_type(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a MapVehicleType."""
    item = await map_vehicle_type.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='MapVehicleType not found')
    item = await map_vehicle_type.remove(db=db, id=id)
    return item
