from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_vehicle_document import vehicle_document
from app.schemas.schemas import VehicleDocument, VehicleDocumentCreate, VehicleDocumentUpdate

router = APIRouter()

@router.get('/', response_model=List[VehicleDocument])
async def read_vehicle_documents(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve VehicleDocuments."""
    items = await vehicle_document.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=VehicleDocument)
async def create_vehicle_document(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: VehicleDocumentCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new VehicleDocument."""
    item = await vehicle_document.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=VehicleDocument)
async def update_vehicle_document(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: VehicleDocumentUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing VehicleDocument."""
    item = await vehicle_document.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleDocument not found')
    item = await vehicle_document.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=VehicleDocument)
async def read_vehicle_document(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get VehicleDocument by ID."""
    item = await vehicle_document.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleDocument not found')
    return item

@router.delete('/{id}', response_model=VehicleDocument)
async def delete_vehicle_document(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a VehicleDocument."""
    item = await vehicle_document.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='VehicleDocument not found')
    item = await vehicle_document.remove(db=db, id=id)
    return item
