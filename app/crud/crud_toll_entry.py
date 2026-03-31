from app.crud.base import CRUDBase
from app.models.models import TollEntry
from app.schemas.schemas import TollEntryCreate, TollEntryUpdate

class CRUDTollEntry(CRUDBase[TollEntry, TollEntryCreate, TollEntryUpdate]):
    pass

toll_entry = CRUDTollEntry(TollEntry)
