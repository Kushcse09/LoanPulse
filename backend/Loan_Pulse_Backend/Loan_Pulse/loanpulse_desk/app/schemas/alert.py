"""
Alert schemas for request/response validation.
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

from app.models.alert import AlertType


class AlertBase(BaseModel):
    """Base alert schema."""
    trigger_date: datetime
    alert_type: AlertType = AlertType.DEADLINE_APPROACHING


class AlertCreate(AlertBase):
    """Schema for alert creation."""
    obligation_id: str


class AlertUpdate(BaseModel):
    """Schema for alert update."""
    sent_status: bool = True


class AlertResponse(AlertBase):
    """Schema for alert response."""
    id: str
    obligation_id: str
    sent_status: bool
    sent_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class AlertWithObligation(AlertResponse):
    """Schema for alert with obligation details."""
    obligation_description: str
    obligation_due_date: datetime
    loan_id: str
    borrower: str
