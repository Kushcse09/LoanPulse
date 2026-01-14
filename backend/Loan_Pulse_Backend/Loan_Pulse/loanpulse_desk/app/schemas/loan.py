"""
Loan schemas for request/response validation.
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Optional, List
from pydantic import BaseModel, Field, field_validator

from app.models.loan import LoanStatus


class LoanBase(BaseModel):
    """Base loan schema with common fields."""
    borrower: str = Field(..., min_length=1, max_length=255)
    lender: str = Field(..., min_length=1, max_length=255)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    amount: Decimal = Field(..., gt=0)
    start_date: date
    maturity_date: date
    
    @field_validator('maturity_date')
    @classmethod
    def maturity_after_start(cls, v, info):
        if 'start_date' in info.data and v <= info.data['start_date']:
            raise ValueError('maturity_date must be after start_date')
        return v


class LoanCreate(LoanBase):
    """Schema for loan creation."""
    pass


class LoanUpdate(BaseModel):
    """Schema for loan update."""
    borrower: Optional[str] = Field(None, min_length=1, max_length=255)
    lender: Optional[str] = Field(None, min_length=1, max_length=255)
    currency: Optional[str] = Field(None, min_length=3, max_length=3)
    amount: Optional[Decimal] = Field(None, gt=0)
    start_date: Optional[date] = None
    maturity_date: Optional[date] = None
    status: Optional[LoanStatus] = None


class LoanResponse(LoanBase):
    """Schema for loan response."""
    id: str
    status: LoanStatus
    created_by: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class LoanListResponse(BaseModel):
    """Schema for paginated loan list."""
    items: List[LoanResponse]
    total: int
    page: int
    page_size: int
    pages: int


class LoanSummary(BaseModel):
    """Schema for loan compliance summary."""
    loan_id: str
    borrower: str
    lender: str
    status: LoanStatus
    total_obligations: int
    pending_obligations: int
    compliant_obligations: int
    breached_obligations: int
    waived_obligations: int
    upcoming_deadlines: int
    compliance_rate: float
