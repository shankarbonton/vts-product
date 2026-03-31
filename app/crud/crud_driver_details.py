from app.crud.base import CRUDBase
from app.models.models import DriverDetails
from app.schemas.schemas import DriverDetailsCreate, DriverDetailsUpdate

class CRUDDriverDetails(CRUDBase[DriverDetails, DriverDetailsCreate, DriverDetailsUpdate]):
    pass

driver_details = CRUDDriverDetails(DriverDetails)
