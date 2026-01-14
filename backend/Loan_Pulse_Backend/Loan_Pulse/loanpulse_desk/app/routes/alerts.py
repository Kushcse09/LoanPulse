"""
Alert management routes.
"""

from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.alert_service import AlertService
from app.services.audit_service import AuditService
from app.schemas.alert import AlertCreate, AlertResponse
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.models.alert import AlertType
from app.utils.exceptions import NotFoundException

router = APIRouter(prefix="/api/v1/alerts", tags=["Alerts"])


@router.get("", response_model=List[AlertResponse])
def list_alerts(
    skip: int = 0,
    limit: int = 100,
    sent_status: Optional[bool] = None,
    alert_type: Optional[AlertType] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all alerts."""
    return AlertService(db).get_all(skip=skip, limit=limit, sent_status=sent_status, alert_type=alert_type)


@router.get("/pending", response_model=List[AlertResponse])
def get_pending_alerts(db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Get all pending alerts that should be triggered."""
    return AlertService(db).get_pending()


@router.post("/schedule", response_model=AlertResponse, status_code=201)
def schedule_alert(
    alert_data: AlertCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Schedule a new alert."""
    service = AlertService(db)
    alert = service.create(alert_data)
    
    AuditService(db).log(
        user_id=current_user.id, action="CREATE",
        entity_type="Alert", entity_id=alert.id,
        details={"obligation_id": alert_data.obligation_id, "trigger_date": str(alert_data.trigger_date)}
    )
    return alert


@router.put("/{alert_id}/mark-sent", response_model=AlertResponse)
def mark_alert_sent(
    alert_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Mark an alert as sent."""
    try:
        service = AlertService(db)
        alert = service.mark_as_sent(alert_id)
        AuditService(db).log(user_id=current_user.id, action="MARK_SENT", entity_type="Alert", entity_id=alert_id)
        return alert
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete("/{alert_id}")
def delete_alert(
    alert_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete an alert."""
    try:
        AlertService(db).delete(alert_id)
        AuditService(db).log(user_id=current_user.id, action="DELETE", entity_type="Alert", entity_id=alert_id)
        return {"message": "Alert deleted successfully"}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)
