from app.crud.base import CRUDBase
from app.models.models import Log
from app.schemas.schemas import LogCreate, LogUpdate

class CRUDLog(CRUDBase[Log, LogCreate, LogUpdate]):
    pass

log = CRUDLog(Log)
