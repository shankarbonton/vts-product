from app.crud.base import CRUDBase
from app.models.models import VehicleStatus
from app.schemas.schemas import VehicleStatusCreate, VehicleStatusUpdate

class CRUDVehicleStatus(CRUDBase[VehicleStatus, VehicleStatusCreate, VehicleStatusUpdate]):
    pass

vehicle_status = CRUDVehicleStatus(VehicleStatus)
