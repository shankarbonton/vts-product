from app.crud.base import CRUDBase
from app.models.models import ServiceDetail
from app.schemas.schemas import ServiceDetailCreate, ServiceDetailUpdate

class CRUDServiceDetail(CRUDBase[ServiceDetail, ServiceDetailCreate, ServiceDetailUpdate]):
    pass

service_detail = CRUDServiceDetail(ServiceDetail)
