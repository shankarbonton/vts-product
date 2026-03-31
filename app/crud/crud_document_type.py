from app.crud.base import CRUDBase
from app.models.models import DocumentType
from app.schemas.schemas import DocumentTypeCreate, DocumentTypeUpdate

class CRUDDocumentType(CRUDBase[DocumentType, DocumentTypeCreate, DocumentTypeUpdate]):
    pass

document_type = CRUDDocumentType(DocumentType)
