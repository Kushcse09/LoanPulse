"""
Obligation model for tracking loan compliance requirements.
"""

import uuid
from datetime import datetime, date
from enum import Enum as PyEnum

from sqlalchemy import Column, String, Date, DateTime, Enum, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class ObligationType(str, PyEnum):
    """Type of obligation."""
    COVENANT = "covenant"
    REPORTING = "reporting"
    ESG = "esg"
    EVENT = "event"
    PAYMENT = "payment"


class ObligationStatus(str, PyEnum):
    """Compliance status of obligation."""
    PENDING = "pending"
    COMPLIANT = "compliant"
    BREACHED = "breached"
    WAIVED = "waived"


class Frequency(str, PyEnum):
    """Recurrence frequency for obligations."""
    ONE_TIME = "one_time"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    QUARTERLY = "quarterly"
    SEMI_ANNUAL = "semi_annual"
    ANNUAL = "annual"


class RiskLevel(str, PyEnum):
    """Risk assessment level."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Obligation(Base):
    """Obligation entity representing compliance requirements."""
    
    __tablename__ = "obligations"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    loan_id = Column(String(36), ForeignKey("loans.id", ondelete="CASCADE"), nullable=False, index=True)
    type = Column(Enum(ObligationType), nullable=False)
    description = Column(Text, nullable=False)
    due_date = Column(Date, nullable=False, index=True)
    frequency = Column(Enum(Frequency), default=Frequency.ONE_TIME, nullable=False)
    status = Column(Enum(ObligationStatus), default=ObligationStatus.PENDING, nullable=False, index=True)
    risk_level = Column(Enum(RiskLevel), default=RiskLevel.MEDIUM, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    loan = relationship("Loan", back_populates="obligations")
    metrics = relationship("CovenantMetric", back_populates="obligation", cascade="all, delete-orphan")
    evidence = relationship("ComplianceEvidence", back_populates="obligation", cascade="all, delete-orphan")
    alerts = relationship("Alert", back_populates="obligation", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Obligation(id={self.id}, type={self.type}, status={self.status})>"
