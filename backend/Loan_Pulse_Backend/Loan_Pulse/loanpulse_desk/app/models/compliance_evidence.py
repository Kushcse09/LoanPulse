"""
ComplianceEvidence model for storing proof of compliance.
"""

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class ComplianceEvidence(Base):
    """Compliance evidence entity for uploaded proof documents."""
    
    __tablename__ = "compliance_evidence"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    obligation_id = Column(String(36), ForeignKey("obligations.id", ondelete="CASCADE"), nullable=False, index=True)
    file_path = Column(String(500), nullable=False)
    filename = Column(String(255), nullable=False)
    uploaded_by = Column(String(36), ForeignKey("users.id"), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    notes = Column(Text, nullable=True)
    
    # Relationships
    obligation = relationship("Obligation", back_populates="evidence")
    uploader = relationship("User", back_populates="uploaded_evidence", foreign_keys=[uploaded_by])
    
    def __repr__(self):
        return f"<ComplianceEvidence(id={self.id}, filename={self.filename})>"
