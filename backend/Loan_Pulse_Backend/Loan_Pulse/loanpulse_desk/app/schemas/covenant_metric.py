"""
CovenantMetric schemas for request/response validation.
"""

from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field


class CovenantMetricBase(BaseModel):
    """Base covenant metric schema."""
    metric_name: str = Field(..., min_length=1, max_length=255)
    threshold: Decimal


class CovenantMetricCreate(CovenantMetricBase):
    """Schema for covenant metric creation."""
    current_value: Optional[Decimal] = None


class CovenantMetricUpdate(BaseModel):
    """Schema for covenant metric update."""
    metric_name: Optional[str] = Field(None, min_length=1, max_length=255)
    threshold: Optional[Decimal] = None
    current_value: Optional[Decimal] = None


class CovenantMetricResponse(CovenantMetricBase):
    """Schema for covenant metric response."""
    id: str
    obligation_id: str
    current_value: Optional[Decimal] = None
    last_updated: datetime
    is_breached: bool = False
    
    class Config:
        from_attributes = True
