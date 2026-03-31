from app.crud.base import CRUDBase
from app.models.models import Component
from app.schemas.schemas import ComponentCreate, ComponentUpdate

class CRUDComponent(CRUDBase[Component, ComponentCreate, ComponentUpdate]):
    pass

component = CRUDComponent(Component)
