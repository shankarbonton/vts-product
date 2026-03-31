from app.crud.base import CRUDBase
from app.models.models import Route
from app.schemas.schemas import RouteCreate, RouteUpdate

class CRUDRoute(CRUDBase[Route, RouteCreate, RouteUpdate]):
    pass

route = CRUDRoute(Route)
