from app.crud.base import CRUDBase
from app.models.models import TripDetails
from app.schemas.schemas import TripDetailsCreate, TripDetailsUpdate

class CRUDTripDetails(CRUDBase[TripDetails, TripDetailsCreate, TripDetailsUpdate]):
    pass

trip_details = CRUDTripDetails(TripDetails)
