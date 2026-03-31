from app.crud.base import CRUDBase
from app.models.models import Permission
from app.schemas.schemas import PermissionCreate, PermissionUpdate

class CRUDPermission(CRUDBase[Permission, PermissionCreate, PermissionUpdate]):
    pass

permission = CRUDPermission(Permission)
