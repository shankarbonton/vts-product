from app.crud.base import CRUDBase
from app.models.models import Geofence
from app.schemas.schemas import GeofenceCreate, GeofenceUpdate

class CRUDGeofence(CRUDBase[Geofence, GeofenceCreate, GeofenceUpdate]):
    pass

geofence = CRUDGeofence(Geofence)
