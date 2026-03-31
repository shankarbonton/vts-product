from app.crud.base import CRUDBase
from app.models.models import AlertReadStatus
from app.schemas.schemas import AlertReadStatusCreate, AlertReadStatusUpdate

class CRUDAlertReadStatus(CRUDBase[AlertReadStatus, AlertReadStatusCreate, AlertReadStatusUpdate]):
    pass

alert_read_status = CRUDAlertReadStatus(AlertReadStatus)
