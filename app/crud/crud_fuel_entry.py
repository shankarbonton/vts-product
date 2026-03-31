from app.crud.base import CRUDBase
from app.models.models import FuelEntry
from app.schemas.schemas import FuelEntryCreate, FuelEntryUpdate

class CRUDFuelEntry(CRUDBase[FuelEntry, FuelEntryCreate, FuelEntryUpdate]):
    pass

fuel_entry = CRUDFuelEntry(FuelEntry)
