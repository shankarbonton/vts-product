from app.crud.base import CRUDBase
from app.models.models import DocumentReminder
from app.schemas.schemas import DocumentReminderCreate, DocumentReminderUpdate

class CRUDDocumentReminder(CRUDBase[DocumentReminder, DocumentReminderCreate, DocumentReminderUpdate]):
    pass

document_reminder = CRUDDocumentReminder(DocumentReminder)
