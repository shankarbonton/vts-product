from app.crud.base import CRUDBase
from app.models.models import ServiceReminder
from app.schemas.schemas import ServiceReminderCreate, ServiceReminderUpdate

class CRUDServiceReminder(CRUDBase[ServiceReminder, ServiceReminderCreate, ServiceReminderUpdate]):
    pass

service_reminder = CRUDServiceReminder(ServiceReminder)
