from app.crud.base import CRUDBase
from app.models.models import VehicleUsageDaily
from app.schemas.schemas import VehicleUsageDailyCreate, VehicleUsageDailyUpdate

class CRUDVehicleUsageDaily(CRUDBase[VehicleUsageDaily, VehicleUsageDailyCreate, VehicleUsageDailyUpdate]):
    pass

vehicle_usage_daily = CRUDVehicleUsageDaily(VehicleUsageDaily)
