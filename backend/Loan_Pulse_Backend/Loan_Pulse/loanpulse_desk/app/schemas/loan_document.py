"""
LoanDocument schemas for request/response validation.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class LoanDocumentBase(BaseModel):
    """Base document schema."""
    filename: str = Field(..., min_length=1, max_length=255)


class LoanDocumentCreate(LoanDocumentBase):
    """Schema for document upload metadata."""
    pass


class LoanDocumentResponse(LoanDocumentBase):
    """Schema for document response."""
    id: str
    loan_id: str
    file_path: str
    upload_date: datetime
    parsed_text: Optional[str] = None
    uploaded_by: str
    
    class Config:
        from_attributes = True


class DocumentParseRequest(BaseModel):
    """Schema for document parsing request."""
    extract_obligations: bool = True
