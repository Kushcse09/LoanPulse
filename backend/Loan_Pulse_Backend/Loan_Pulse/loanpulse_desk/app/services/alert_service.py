"""
Alert service for deadline notification management.
"""

from typing import Optional, List
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models.alert import Alert, AlertType
from app.models.obligation import Obligation, ObligationStatus
from app.schemas.alert import AlertCreate, AlertWithObligation
from app.utils.exceptions import NotFoundException


class AlertService:
    """Service for alert operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, alert_id: str) -> Alert:
        """
        Get alert by ID.
        
        Args:
            alert_id: Alert's unique identifier
            
        Returns:
            Alert instance
            
        Raises:
            NotFoundException: If alert not found
        """
        alert = self.db.query(Alert).filter(Alert.id == alert_id).first()
        if not alert:
            raise NotFoundException("Alert", alert_id)
        return alert
    
    def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        sent_status: Optional[bool] = None,
        alert_type: Optional[AlertType] = None
    ) -> List[Alert]:
        """
        Get all alerts with optional filtering.
        
        Args:
            skip: Number of records to skip
            limit: Maximum records to return
            sent_status: Filter by sent status
            alert_type: Filter by alert type
            
        Returns:
            List of Alert instances
        """
        query = self.db.query(Alert)
        
        if sent_status is not None:
            query = query.filter(Alert.sent_status == sent_status)
        
        if alert_type:
            query = query.filter(Alert.alert_type == alert_type)
        
        return query.order_by(Alert.trigger_date.desc()).offset(skip).limit(limit).all()
    
    def get_pending(self) -> List[Alert]:
        """
        Get all pending (unsent) alerts that should be triggered.
        
        Returns:
            List of pending Alert instances
        """
        now = datetime.utcnow()
        
        return self.db.query(Alert).filter(
            and_(
                Alert.sent_status == False,
                Alert.trigger_date <= now
            )
        ).order_by(Alert.trigger_date.asc()).all()
    
    def create(self, alert_data: AlertCreate) -> Alert:
        """
        Create a new alert.
        
        Args:
            alert_data: Alert creation data
            
        Returns:
            Created Alert instance
        """
        alert = Alert(
            obligation_id=alert_data.obligation_id,
            trigger_date=alert_data.trigger_date,
            alert_type=alert_data.alert_type
        )
        
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        
        return alert
    
    def schedule_for_obligation(
        self,
        obligation_id: str,
        days_before: int = 7
    ) -> Alert:
        """
        Schedule an alert for an obligation deadline.
        
        Args:
            obligation_id: Obligation's unique identifier
            days_before: Days before due date to trigger alert
            
        Returns:
            Created Alert instance
        """
        obligation = self.db.query(Obligation).filter(
            Obligation.id == obligation_id
        ).first()
        
        if not obligation:
            raise NotFoundException("Obligation", obligation_id)
        
        # Calculate trigger date
        trigger_date = datetime.combine(
            obligation.due_date - timedelta(days=days_before),
            datetime.min.time()
        )
        
        alert = Alert(
            obligation_id=obligation_id,
            trigger_date=trigger_date,
            alert_type=AlertType.DEADLINE_APPROACHING
        )
        
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        
        return alert
    
    def mark_as_sent(self, alert_id: str) -> Alert:
        """
        Mark an alert as sent.
        
        Args:
            alert_id: Alert's unique identifier
            
        Returns:
            Updated Alert instance
        """
        alert = self.get_by_id(alert_id)
        alert.sent_status = True
        alert.sent_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(alert)
        
        return alert
    
    def delete(self, alert_id: str) -> bool:
        """
        Delete an alert.
        
        Args:
            alert_id: Alert's unique identifier
            
        Returns:
            True if deleted
        """
        alert = self.get_by_id(alert_id)
        self.db.delete(alert)
        self.db.commit()
        return True
    
    def count_by_status(self) -> dict:
        """
        Count alerts by sent status.
        
        Returns:
            Dictionary with status counts
        """
        sent = self.db.query(Alert).filter(Alert.sent_status == True).count()
        pending = self.db.query(Alert).filter(Alert.sent_status == False).count()
        
        return {
            "sent": sent,
            "pending": pending,
            "total": sent + pending
        }
    
    def count_by_type(self) -> dict:
        """
        Count alerts by type.
        
        Returns:
            Dictionary with type counts
        """
        result = {}
        for alert_type in AlertType:
            count = self.db.query(Alert).filter(
                Alert.alert_type == alert_type
            ).count()
            result[alert_type.value] = count
        return result
