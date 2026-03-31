from app.crud.base import CRUDBase
from app.models.models import Permit
from app.schemas.schemas import PermitCreate, PermitUpdate

class CRUDPermit(CRUDBase[Permit, PermitCreate, PermitUpdate]):
    pass

permit = CRUDPermit(Permit)
