"""
ComplianceEvidence schemas for request/response validation.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ComplianceEvidenceBase(BaseModel):
    """Base evidence schema."""
    notes: Optional[str] = None


class ComplianceEvidenceCreate(ComplianceEvidenceBase):
    """Schema for evidence upload metadata."""
    filename: str = Field(..., min_length=1, max_length=255)


class ComplianceEvidenceResponse(ComplianceEvidenceBase):
    """Schema for evidence response."""
    id: str
    obligation_id: str
    file_path: str
    filename: str
    uploaded_by: str
    timestamp: datetime
    
    class Config:
        from_attributes = True
