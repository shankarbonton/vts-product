from app.crud.base import CRUDBase
from app.models.models import TripExpense
from app.schemas.schemas import TripExpenseCreate, TripExpenseUpdate

class CRUDTripExpense(CRUDBase[TripExpense, TripExpenseCreate, TripExpenseUpdate]):
    pass

trip_expense = CRUDTripExpense(TripExpense)
