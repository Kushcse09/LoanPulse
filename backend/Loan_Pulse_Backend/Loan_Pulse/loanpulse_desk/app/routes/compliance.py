"""
Compliance status and evidence routes.
"""

from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.compliance_service import ComplianceService
from app.services.audit_service import AuditService
from app.schemas.obligation import ObligationResponse, ObligationStatusUpdate
from app.schemas.compliance_evidence import ComplianceEvidenceResponse
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.models.obligation import ObligationStatus
from app.utils.exceptions import NotFoundException

router = APIRouter(tags=["Compliance"])


@router.put("/api/v1/obligations/{obligation_id}/status", response_model=ObligationResponse)
def update_compliance_status(
    obligation_id: str,
    status_update: ObligationStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update the compliance status of an obligation."""
    try:
        service = ComplianceService(db)
        obligation = service.update_obligation_status(obligation_id, status_update.status, status_update.notes)
        
        AuditService(db).log(
            user_id=current_user.id, action="STATUS_CHANGE",
            entity_type="Obligation", entity_id=obligation_id,
            details={"new_status": status_update.status.value, "notes": status_update.notes}
        )
        return obligation
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.get("/api/v1/obligations/{obligation_id}/evidence", response_model=List[ComplianceEvidenceResponse])
def list_evidence(obligation_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """List all evidence for an obligation."""
    return ComplianceService(db).get_evidence_by_obligation(obligation_id)


@router.post("/api/v1/obligations/{obligation_id}/evidence", response_model=ComplianceEvidenceResponse, status_code=201)
async def upload_evidence(
    obligation_id: str,
    file: UploadFile = File(...),
    notes: Optional[str] = Form(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Upload compliance evidence."""
    service = ComplianceService(db)
    evidence = await service.upload_evidence(obligation_id, file, current_user.id, notes)
    
    AuditService(db).log(
        user_id=current_user.id, action="UPLOAD",
        entity_type="ComplianceEvidence", entity_id=evidence.id,
        details={"obligation_id": obligation_id, "filename": file.filename}
    )
    return evidence


@router.get("/api/v1/evidence/{evidence_id}/download")
def download_evidence(evidence_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Download an evidence file."""
    try:
        service = ComplianceService(db)
        evidence = service.get_evidence_by_id(evidence_id)
        file_path = service.get_evidence_file_path(evidence_id)
        return FileResponse(file_path, filename=evidence.filename)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete("/api/v1/evidence/{evidence_id}")
def delete_evidence(evidence_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Delete an evidence file."""
    try:
        ComplianceService(db).delete_evidence(evidence_id)
        AuditService(db).log(user_id=current_user.id, action="DELETE", entity_type="ComplianceEvidence", entity_id=evidence_id)
        return {"message": "Evidence deleted successfully"}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)
