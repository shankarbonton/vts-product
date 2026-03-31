from app.crud.base import CRUDBase
from app.models.models import Submodule
from app.schemas.schemas import SubmoduleCreate, SubmoduleUpdate

class CRUDSubmodule(CRUDBase[Submodule, SubmoduleCreate, SubmoduleUpdate]):
    pass

submodule = CRUDSubmodule(Submodule)
