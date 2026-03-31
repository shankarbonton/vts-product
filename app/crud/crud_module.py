from app.crud.base import CRUDBase
from app.models.models import Module
from app.schemas.schemas import ModuleCreate, ModuleUpdate

class CRUDModule(CRUDBase[Module, ModuleCreate, ModuleUpdate]):
    pass

module = CRUDModule(Module)
