from app.crud.base import CRUDBase
from app.models.models import MapVehicleType
from app.schemas.schemas import MapVehicleTypeCreate, MapVehicleTypeUpdate

class CRUDMapVehicleType(CRUDBase[MapVehicleType, MapVehicleTypeCreate, MapVehicleTypeUpdate]):
    pass

map_vehicle_type = CRUDMapVehicleType(MapVehicleType)
