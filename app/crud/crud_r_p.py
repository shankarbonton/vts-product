from app.crud.base import CRUDBase
from app.models.models import RP
from app.schemas.schemas import RPCreate, RPUpdate

class CRUDRP(CRUDBase[RP, RPCreate, RPUpdate]):
    pass

r_p = CRUDRP(RP)
