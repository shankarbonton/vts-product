from app.crud.base import CRUDBase
from app.models.models import Device
from app.schemas.schemas import DeviceCreate, DeviceUpdate

class CRUDDevice(CRUDBase[Device, DeviceCreate, DeviceUpdate]):
    pass

device = CRUDDevice(Device)
