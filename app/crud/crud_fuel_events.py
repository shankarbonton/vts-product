from app.crud.base import CRUDBase
from app.models.models import FuelEvents
from app.schemas.schemas import FuelEventsCreate, FuelEventsUpdate

class CRUDFuelEvents(CRUDBase[FuelEvents, FuelEventsCreate, FuelEventsUpdate]):
    pass

fuel_events = CRUDFuelEvents(FuelEvents)
