from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_alerts import alerts
from app.schemas.schemas import Alerts, AlertsCreate, AlertsUpdate

router = APIRouter()

@router.get('/', response_model=List[Alerts])
async def read_alertss(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Alertss."""
    items = await alerts.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Alerts)
async def create_alerts(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: AlertsCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Alerts."""
    item = await alerts.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Alerts)
async def update_alerts(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: AlertsUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Alerts."""
    item = await alerts.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Alerts not found')
    item = await alerts.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Alerts)
async def read_alerts(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Alerts by ID."""
    item = await alerts.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Alerts not found')
    return item

@router.delete('/{id}', response_model=Alerts)
async def delete_alerts(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Alerts."""
    item = await alerts.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Alerts not found')
    item = await alerts.remove(db=db, id=id)
    return item
