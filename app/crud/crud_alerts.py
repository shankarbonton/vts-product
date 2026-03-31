from app.crud.base import CRUDBase
from app.models.models import Alerts
from app.schemas.schemas import AlertsCreate, AlertsUpdate

class CRUDAlerts(CRUDBase[Alerts, AlertsCreate, AlertsUpdate]):
    pass

alerts = CRUDAlerts(Alerts)
