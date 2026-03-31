from app.crud.base import CRUDBase
from app.models.models import TrackingData
from app.schemas.schemas import TrackingDataCreate, TrackingDataUpdate

class CRUDTrackingData(CRUDBase[TrackingData, TrackingDataCreate, TrackingDataUpdate]):
    pass

tracking_data = CRUDTrackingData(TrackingData)
