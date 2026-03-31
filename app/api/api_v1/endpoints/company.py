from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_company import company
from app.schemas.schemas import Company, CompanyCreate, CompanyUpdate

router = APIRouter()

@router.get('/', response_model=List[Company])
async def read_companys(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Companys."""
    items = await company.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=Company)
async def create_company(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: CompanyCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new Company."""
    item = await company.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=Company)
async def update_company(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: CompanyUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing Company."""
    item = await company.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Company not found')
    item = await company.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=Company)
async def read_company(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get Company by ID."""
    item = await company.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Company not found')
    return item

@router.delete('/{id}', response_model=Company)
async def delete_company(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a Company."""
    item = await company.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='Company not found')
    item = await company.remove(db=db, id=id)
    return item
