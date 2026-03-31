from app.crud.base import CRUDBase
from app.models.models import VehicleType
from app.schemas.schemas import VehicleTypeCreate, VehicleTypeUpdate

class CRUDVehicleType(CRUDBase[VehicleType, VehicleTypeCreate, VehicleTypeUpdate]):
    pass

vehicle_type = CRUDVehicleType(VehicleType)
