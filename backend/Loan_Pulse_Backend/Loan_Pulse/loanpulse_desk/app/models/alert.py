"""
Alert model for deadline notifications.
"""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

from sqlalchemy import Column, String, DateTime, Boolean, Enum, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class AlertType(str, PyEnum):
    """Type of alert notification."""
    DEADLINE_APPROACHING = "deadline_approaching"
    DEADLINE_OVERDUE = "deadline_overdue"
    COVENANT_BREACH = "covenant_breach"
    DOCUMENT_REQUIRED = "document_required"


class Alert(Base):
    """Alert entity for tracking notifications."""
    
    __tablename__ = "alerts"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    obligation_id = Column(String(36), ForeignKey("obligations.id", ondelete="CASCADE"), nullable=False, index=True)
    trigger_date = Column(DateTime, nullable=False, index=True)
    alert_type = Column(Enum(AlertType), default=AlertType.DEADLINE_APPROACHING, nullable=False)
    sent_status = Column(Boolean, default=False, nullable=False)
    sent_at = Column(DateTime, nullable=True)
    
    # Relationships
    obligation = relationship("Obligation", back_populates="alerts")
    
    def __repr__(self):
        return f"<Alert(id={self.id}, type={self.alert_type}, sent={self.sent_status})>"
