from app.crud.base import CRUDBase
from app.models.models import Role_Permission
from app.schemas.schemas import Role_PermissionCreate, Role_PermissionUpdate

class CRUDRole_Permission(CRUDBase[Role_Permission, Role_PermissionCreate, Role_PermissionUpdate]):
    pass

role__permission = CRUDRole_Permission(Role_Permission)
