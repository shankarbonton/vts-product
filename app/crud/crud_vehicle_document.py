from app.crud.base import CRUDBase
from app.models.models import VehicleDocument
from app.schemas.schemas import VehicleDocumentCreate, VehicleDocumentUpdate

class CRUDVehicleDocument(CRUDBase[VehicleDocument, VehicleDocumentCreate, VehicleDocumentUpdate]):
    pass

vehicle_document = CRUDVehicleDocument(VehicleDocument)
