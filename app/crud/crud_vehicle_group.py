from app.crud.base import CRUDBase
from app.models.models import VehicleGroup
from app.schemas.schemas import VehicleGroupCreate, VehicleGroupUpdate

class CRUDVehicleGroup(CRUDBase[VehicleGroup, VehicleGroupCreate, VehicleGroupUpdate]):
    pass

vehicle_group = CRUDVehicleGroup(VehicleGroup)
