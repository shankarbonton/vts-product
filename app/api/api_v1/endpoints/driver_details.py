from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_driver_details import driver_details
from app.schemas.schemas import DriverDetails, DriverDetailsCreate, DriverDetailsUpdate

router = APIRouter()

@router.get('/', response_model=List[DriverDetails])
async def read_driver_detailss(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve DriverDetailss."""
    items = await driver_details.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=DriverDetails)
async def create_driver_details(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: DriverDetailsCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new DriverDetails."""
    item = await driver_details.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=DriverDetails)
async def update_driver_details(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: DriverDetailsUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing DriverDetails."""
    item = await driver_details.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='DriverDetails not found')
    item = await driver_details.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=DriverDetails)
async def read_driver_details(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get DriverDetails by ID."""
    item = await driver_details.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='DriverDetails not found')
    return item

@router.delete('/{id}', response_model=DriverDetails)
async def delete_driver_details(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a DriverDetails."""
    item = await driver_details.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='DriverDetails not found')
    item = await driver_details.remove(db=db, id=id)
    return item
