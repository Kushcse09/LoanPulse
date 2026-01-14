"""
Audit log query routes.
"""

from typing import Optional, List
from datetime import datetime
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.audit_service import AuditService
from app.schemas.audit_log import AuditLogResponse, AuditLogQuery, AuditLogListResponse
from app.auth.dependencies import get_current_active_user, require_role
from app.models.user import User, UserRole

router = APIRouter(prefix="/api/v1/audit-logs", tags=["Audit Logs"])


@router.get("", response_model=AuditLogListResponse)
def query_audit_logs(
    user_id: Optional[str] = None,
    entity_type: Optional[str] = None,
    entity_id: Optional[str] = None,
    action: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COMPLIANCE_OFFICER]))
):
    """Query audit logs with filtering."""
    query_params = AuditLogQuery(
        user_id=user_id,
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        start_date=start_date,
        end_date=end_date,
        page=page,
        page_size=page_size
    )
    return AuditService(db).query(query_params)


@router.get("/entity/{entity_type}/{entity_id}", response_model=List[AuditLogResponse])
def get_entity_audit_logs(
    entity_type: str,
    entity_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all audit logs for a specific entity."""
    return AuditService(db).get_by_entity(entity_type, entity_id)
