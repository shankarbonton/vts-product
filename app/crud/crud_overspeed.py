from app.crud.base import CRUDBase
from app.models.models import Overspeed
from app.schemas.schemas import OverspeedCreate, OverspeedUpdate

class CRUDOverspeed(CRUDBase[Overspeed, OverspeedCreate, OverspeedUpdate]):
    pass

overspeed = CRUDOverspeed(Overspeed)
