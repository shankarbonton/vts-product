from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.crud.crud_trip_expense import trip_expense
from app.schemas.schemas import TripExpense, TripExpenseCreate, TripExpenseUpdate

router = APIRouter()

@router.get('/', response_model=List[TripExpense])
async def read_trip_expenses(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve TripExpenses."""
    items = await trip_expense.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=TripExpense)
async def create_trip_expense(
    *, db: AsyncSession = Depends(deps.get_db),
    item_in: TripExpenseCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new TripExpense."""
    item = await trip_expense.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=TripExpense)
async def update_trip_expense(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: TripExpenseUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing TripExpense."""
    item = await trip_expense.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TripExpense not found')
    item = await trip_expense.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=TripExpense)
async def read_trip_expense(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get TripExpense by ID."""
    item = await trip_expense.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TripExpense not found')
    return item

@router.delete('/{id}', response_model=TripExpense)
async def delete_trip_expense(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a TripExpense."""
    item = await trip_expense.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='TripExpense not found')
    item = await trip_expense.remove(db=db, id=id)
    return item
