"""
Obligation management routes.
"""

from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.obligation_service import ObligationService
from app.services.audit_service import AuditService
from app.schemas.obligation import ObligationCreate, ObligationUpdate, ObligationResponse, UpcomingObligation
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.models.obligation import ObligationStatus, ObligationType, RiskLevel
from app.utils.exceptions import NotFoundException

router = APIRouter(tags=["Obligations"])


@router.get("/api/v1/loans/{loan_id}/obligations", response_model=List[ObligationResponse])
def list_loan_obligations(
    loan_id: str,
    status: Optional[ObligationStatus] = None,
    type: Optional[ObligationType] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all obligations for a loan."""
    return ObligationService(db).get_by_loan(loan_id, status=status, obligation_type=type)


@router.post("/api/v1/loans/{loan_id}/obligations", response_model=ObligationResponse, status_code=201)
def create_obligation(
    loan_id: str,
    obligation_data: ObligationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new obligation."""
    service = ObligationService(db)
    obligation = service.create(loan_id, obligation_data)
    
    AuditService(db).log(
        user_id=current_user.id, action="CREATE",
        entity_type="Obligation", entity_id=obligation.id,
        details={"loan_id": loan_id, "type": obligation.type.value}
    )
    return obligation


@router.get("/api/v1/obligations/upcoming", response_model=List[UpcomingObligation])
def get_upcoming_obligations(
    days: int = Query(30, ge=1, le=365),
    risk_level: Optional[RiskLevel] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get upcoming deadlines across all loans."""
    return ObligationService(db).get_upcoming(days=days, risk_level=risk_level)


@router.get("/api/v1/obligations/{obligation_id}", response_model=ObligationResponse)
def get_obligation(obligation_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Get obligation by ID."""
    try:
        return ObligationService(db).get_by_id(obligation_id)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.put("/api/v1/obligations/{obligation_id}", response_model=ObligationResponse)
def update_obligation(obligation_id: str, data: ObligationUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Update an obligation."""
    try:
        service = ObligationService(db)
        obligation = service.update(obligation_id, data)
        AuditService(db).log(user_id=current_user.id, action="UPDATE", entity_type="Obligation", entity_id=obligation_id, details=data.model_dump(exclude_unset=True))
        return obligation
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete("/api/v1/obligations/{obligation_id}")
def delete_obligation(obligation_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Delete an obligation."""
    try:
        ObligationService(db).delete(obligation_id)
        AuditService(db).log(user_id=current_user.id, action="DELETE", entity_type="Obligation", entity_id=obligation_id)
        return {"message": "Obligation deleted successfully"}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)
