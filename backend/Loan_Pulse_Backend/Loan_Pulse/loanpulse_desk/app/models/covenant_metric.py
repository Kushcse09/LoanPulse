"""
CovenantMetric model for tracking covenant thresholds and values.
"""

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Numeric, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class CovenantMetric(Base):
    """Covenant metric entity for tracking financial ratios and thresholds."""
    
    __tablename__ = "covenant_metrics"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    obligation_id = Column(String(36), ForeignKey("obligations.id", ondelete="CASCADE"), nullable=False, index=True)
    metric_name = Column(String(255), nullable=False)
    threshold = Column(Numeric(precision=18, scale=4), nullable=False)
    current_value = Column(Numeric(precision=18, scale=4), nullable=True)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    obligation = relationship("Obligation", back_populates="metrics")
    
    def __repr__(self):
        return f"<CovenantMetric(id={self.id}, metric={self.metric_name}, threshold={self.threshold})>"
