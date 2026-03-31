from app.crud.base import CRUDBase
from app.models.models import VehicleBehaviorEvent
from app.schemas.schemas import VehicleBehaviorEventCreate, VehicleBehaviorEventUpdate

class CRUDVehicleBehaviorEvent(CRUDBase[VehicleBehaviorEvent, VehicleBehaviorEventCreate, VehicleBehaviorEventUpdate]):
    pass

vehicle_behavior_event = CRUDVehicleBehaviorEvent(VehicleBehaviorEvent)
