"""
Document upload and retrieval routes.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.document_service import DocumentService
from app.services.audit_service import AuditService
from app.schemas.loan_document import LoanDocumentResponse
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.utils.exceptions import NotFoundException

router = APIRouter(tags=["Documents"])


@router.get("/api/v1/loans/{loan_id}/documents", response_model=List[LoanDocumentResponse])
def list_loan_documents(
    loan_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all documents for a loan."""
    return DocumentService(db).get_by_loan(loan_id)


@router.post("/api/v1/loans/{loan_id}/documents", response_model=LoanDocumentResponse, status_code=201)
async def upload_document(
    loan_id: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Upload a document for a loan."""
    service = DocumentService(db)
    document = await service.upload(loan_id, file, current_user.id)
    
    AuditService(db).log(
        user_id=current_user.id, action="UPLOAD",
        entity_type="LoanDocument", entity_id=document.id,
        details={"loan_id": loan_id, "filename": file.filename}
    )
    return document


@router.get("/api/v1/documents/{document_id}", response_model=LoanDocumentResponse)
def get_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get document details."""
    try:
        return DocumentService(db).get_by_id(document_id)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.get("/api/v1/documents/{document_id}/download")
def download_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Download a document file."""
    try:
        service = DocumentService(db)
        doc = service.get_by_id(document_id)
        file_path = service.get_file_path(document_id)
        return FileResponse(file_path, filename=doc.filename)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.post("/api/v1/documents/{document_id}/parse")
def parse_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Parse document text."""
    try:
        service = DocumentService(db)
        parsed_text = service.parse_document(document_id)
        return {"document_id": document_id, "parsed_text": parsed_text}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete("/api/v1/documents/{document_id}")
def delete_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a document."""
    try:
        DocumentService(db).delete(document_id)
        AuditService(db).log(user_id=current_user.id, action="DELETE", entity_type="LoanDocument", entity_id=document_id)
        return {"message": "Document deleted successfully"}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)
