from app.crud.base import CRUDBase
from app.models.models import VehiclePermit
from app.schemas.schemas import VehiclePermitCreate, VehiclePermitUpdate

class CRUDVehiclePermit(CRUDBase[VehiclePermit, VehiclePermitCreate, VehiclePermitUpdate]):
    pass

vehicle_permit = CRUDVehiclePermit(VehiclePermit)
