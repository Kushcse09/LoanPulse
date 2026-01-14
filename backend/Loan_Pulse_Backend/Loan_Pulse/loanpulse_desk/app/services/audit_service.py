"""
Audit service for immutable action logging.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models.audit_log import AuditLog
from app.models.user import User
from app.schemas.audit_log import AuditLogResponse, AuditLogQuery, AuditLogListResponse


class AuditService:
    """Service for audit log operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def log(
        self,
        user_id: str,
        action: str,
        entity_type: str,
        entity_id: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ) -> AuditLog:
        """Create an immutable audit log entry."""
        audit_log = AuditLog(
            user_id=user_id,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            details=details
        )
        
        self.db.add(audit_log)
        self.db.commit()
        self.db.refresh(audit_log)
        return audit_log
    
    def query(self, query_params: AuditLogQuery) -> AuditLogListResponse:
        """Query audit logs with filtering and pagination."""
        query = self.db.query(AuditLog, User).join(User, AuditLog.user_id == User.id)
        
        if query_params.user_id:
            query = query.filter(AuditLog.user_id == query_params.user_id)
        if query_params.entity_type:
            query = query.filter(AuditLog.entity_type == query_params.entity_type)
        if query_params.entity_id:
            query = query.filter(AuditLog.entity_id == query_params.entity_id)
        if query_params.action:
            query = query.filter(AuditLog.action == query_params.action)
        if query_params.start_date:
            query = query.filter(AuditLog.timestamp >= query_params.start_date)
        if query_params.end_date:
            query = query.filter(AuditLog.timestamp <= query_params.end_date)
        
        total = query.count()
        pages = (total + query_params.page_size - 1) // query_params.page_size
        skip = (query_params.page - 1) * query_params.page_size
        
        results = query.order_by(AuditLog.timestamp.desc()).offset(skip).limit(query_params.page_size).all()
        
        items = [
            AuditLogResponse(
                id=log.id, user_id=log.user_id, user_name=user.name,
                action=log.action, entity_type=log.entity_type,
                entity_id=log.entity_id, details=log.details, timestamp=log.timestamp
            ) for log, user in results
        ]
        
        return AuditLogListResponse(items=items, total=total, page=query_params.page, page_size=query_params.page_size, pages=pages)
    
    def get_by_entity(self, entity_type: str, entity_id: str) -> List[AuditLogResponse]:
        """Get all audit logs for a specific entity."""
        results = self.db.query(AuditLog, User).join(User, AuditLog.user_id == User.id).filter(
            and_(AuditLog.entity_type == entity_type, AuditLog.entity_id == entity_id)
        ).order_by(AuditLog.timestamp.desc()).all()
        
        return [
            AuditLogResponse(
                id=log.id, user_id=log.user_id, user_name=user.name,
                action=log.action, entity_type=log.entity_type,
                entity_id=log.entity_id, details=log.details, timestamp=log.timestamp
            ) for log, user in results
        ]
