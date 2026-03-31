from app.crud.base import CRUDBase
from app.models.models import ServiceEntry
from app.schemas.schemas import ServiceEntryCreate, ServiceEntryUpdate

class CRUDServiceEntry(CRUDBase[ServiceEntry, ServiceEntryCreate, ServiceEntryUpdate]):
    pass

service_entry = CRUDServiceEntry(ServiceEntry)
