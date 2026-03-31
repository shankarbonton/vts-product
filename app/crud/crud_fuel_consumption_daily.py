from app.crud.base import CRUDBase
from app.models.models import FuelConsumptionDaily
from app.schemas.schemas import FuelConsumptionDailyCreate, FuelConsumptionDailyUpdate

class CRUDFuelConsumptionDaily(CRUDBase[FuelConsumptionDaily, FuelConsumptionDailyCreate, FuelConsumptionDailyUpdate]):
    pass

fuel_consumption_daily = CRUDFuelConsumptionDaily(FuelConsumptionDaily)
