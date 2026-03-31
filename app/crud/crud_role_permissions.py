from app.crud.base import CRUDBase
from app.models.models import RolePermissions
from app.schemas.schemas import RolePermissionsCreate, RolePermissionsUpdate

class CRUDRolePermissions(CRUDBase[RolePermissions, RolePermissionsCreate, RolePermissionsUpdate]):
    pass

role_permissions = CRUDRolePermissions(RolePermissions)
