from app.crud.base import CRUDBase
from app.models.models import PlantGeofence
from app.schemas.schemas import PlantGeofenceCreate, PlantGeofenceUpdate

class CRUDPlantGeofence(CRUDBase[PlantGeofence, PlantGeofenceCreate, PlantGeofenceUpdate]):
    pass

plant_geofence = CRUDPlantGeofence(PlantGeofence)
