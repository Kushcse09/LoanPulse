"""
Obligation schemas for request/response validation.
"""

from datetime import date, datetime
from typing import Optional, List
from pydantic import BaseModel, Field

from app.models.obligation import ObligationType, ObligationStatus, Frequency, RiskLevel


class ObligationBase(BaseModel):
    """Base obligation schema."""
    type: ObligationType
    description: str = Field(..., min_length=1)
    due_date: date
    frequency: Frequency = Frequency.ONE_TIME
    risk_level: RiskLevel = RiskLevel.MEDIUM


class ObligationCreate(ObligationBase):
    """Schema for obligation creation."""
    pass


class ObligationUpdate(BaseModel):
    """Schema for obligation update."""
    type: Optional[ObligationType] = None
    description: Optional[str] = Field(None, min_length=1)
    due_date: Optional[date] = None
    frequency: Optional[Frequency] = None
    status: Optional[ObligationStatus] = None
    risk_level: Optional[RiskLevel] = None


class ObligationResponse(ObligationBase):
    """Schema for obligation response."""
    id: str
    loan_id: str
    status: ObligationStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ObligationStatusUpdate(BaseModel):
    """Schema for updating obligation status."""
    status: ObligationStatus
    notes: Optional[str] = None


class UpcomingObligation(BaseModel):
    """Schema for upcoming deadline display."""
    id: str
    loan_id: str
    borrower: str
    type: ObligationType
    description: str
    due_date: date
    days_remaining: int
    status: ObligationStatus
    risk_level: RiskLevel


class ObligationParseRequest(BaseModel):
    """Schema for creating obligations from parsed text."""
    document_id: str
    parsed_obligations: List[ObligationCreate]
