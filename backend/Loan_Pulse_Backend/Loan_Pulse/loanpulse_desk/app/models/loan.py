"""
Loan model for tracking loan agreements.
"""

import uuid
from datetime import datetime, date
from decimal import Decimal
from enum import Enum as PyEnum

from sqlalchemy import Column, String, Date, DateTime, Enum, Numeric, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class LoanStatus(str, PyEnum):
    """Loan lifecycle status."""
    ACTIVE = "active"
    MATURED = "matured"
    DEFAULTED = "defaulted"
    TERMINATED = "terminated"


class Loan(Base):
    """Loan agreement entity."""
    
    __tablename__ = "loans"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    borrower = Column(String(255), nullable=False, index=True)
    lender = Column(String(255), nullable=False, index=True)
    currency = Column(String(3), nullable=False, default="USD")
    amount = Column(Numeric(precision=18, scale=2), nullable=False)
    start_date = Column(Date, nullable=False)
    maturity_date = Column(Date, nullable=False)
    status = Column(Enum(LoanStatus), default=LoanStatus.ACTIVE, nullable=False)
    created_by = Column(String(36), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    created_by_user = relationship("User", back_populates="loans", foreign_keys=[created_by])
    documents = relationship("LoanDocument", back_populates="loan", cascade="all, delete-orphan")
    obligations = relationship("Obligation", back_populates="loan", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Loan(id={self.id}, borrower={self.borrower}, amount={self.amount})>"
