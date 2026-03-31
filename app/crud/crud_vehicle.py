from app.crud.base import CRUDBase
from app.models.models import Vehicle
from app.schemas.schemas import VehicleCreate, VehicleUpdate

class CRUDVehicle(CRUDBase[Vehicle, VehicleCreate, VehicleUpdate]):
    pass

vehicle = CRUDVehicle(Vehicle)
