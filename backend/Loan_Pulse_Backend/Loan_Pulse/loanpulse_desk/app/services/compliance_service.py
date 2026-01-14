"""
Compliance service for evidence management and status updates.
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from fastapi import UploadFile

from app.models.compliance_evidence import ComplianceEvidence
from app.models.obligation import Obligation, ObligationStatus
from app.utils.exceptions import NotFoundException
from app.utils.file_handler import file_handler


class ComplianceService:
    """Service for compliance evidence operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_evidence_by_id(self, evidence_id: str) -> ComplianceEvidence:
        """
        Get evidence by ID.
        
        Args:
            evidence_id: Evidence's unique identifier
            
        Returns:
            ComplianceEvidence instance
            
        Raises:
            NotFoundException: If evidence not found
        """
        evidence = self.db.query(ComplianceEvidence).filter(
            ComplianceEvidence.id == evidence_id
        ).first()
        if not evidence:
            raise NotFoundException("ComplianceEvidence", evidence_id)
        return evidence
    
    def get_evidence_by_obligation(self, obligation_id: str) -> List[ComplianceEvidence]:
        """
        Get all evidence for an obligation.
        
        Args:
            obligation_id: Obligation's unique identifier
            
        Returns:
            List of ComplianceEvidence instances
        """
        return self.db.query(ComplianceEvidence).filter(
            ComplianceEvidence.obligation_id == obligation_id
        ).order_by(ComplianceEvidence.timestamp.desc()).all()
    
    async def upload_evidence(
        self,
        obligation_id: str,
        file: UploadFile,
        uploaded_by: str,
        notes: Optional[str] = None
    ) -> ComplianceEvidence:
        """
        Upload compliance evidence.
        
        Args:
            obligation_id: Associated obligation ID
            file: Uploaded file
            uploaded_by: ID of the user uploading
            notes: Optional notes about the evidence
            
        Returns:
            Created ComplianceEvidence instance
        """
        # Save file to storage
        file_path = await file_handler.save_evidence(file, obligation_id, file.filename)
        
        # Create evidence record
        evidence = ComplianceEvidence(
            obligation_id=obligation_id,
            file_path=file_path,
            filename=file.filename,
            uploaded_by=uploaded_by,
            notes=notes
        )
        
        self.db.add(evidence)
        self.db.commit()
        self.db.refresh(evidence)
        
        return evidence
    
    def delete_evidence(self, evidence_id: str) -> bool:
        """
        Delete compliance evidence.
        
        Args:
            evidence_id: Evidence's unique identifier
            
        Returns:
            True if deleted
        """
        evidence = self.get_evidence_by_id(evidence_id)
        
        # Delete file from storage
        file_handler.delete_file(evidence.file_path)
        
        # Delete database record
        self.db.delete(evidence)
        self.db.commit()
        
        return True
    
    def get_evidence_file_path(self, evidence_id: str) -> str:
        """
        Get the full file path for downloading evidence.
        
        Args:
            evidence_id: Evidence's unique identifier
            
        Returns:
            Full path to the file
        """
        evidence = self.get_evidence_by_id(evidence_id)
        return str(file_handler.get_full_path(evidence.file_path))
    
    def update_obligation_status(
        self,
        obligation_id: str,
        status: ObligationStatus,
        notes: Optional[str] = None
    ) -> Obligation:
        """
        Update the compliance status of an obligation.
        
        Args:
            obligation_id: Obligation's unique identifier
            status: New compliance status
            notes: Optional notes about the status change
            
        Returns:
            Updated Obligation instance
        """
        obligation = self.db.query(Obligation).filter(
            Obligation.id == obligation_id
        ).first()
        
        if not obligation:
            raise NotFoundException("Obligation", obligation_id)
        
        obligation.status = status
        
        self.db.commit()
        self.db.refresh(obligation)
        
        return obligation
    
    def count_evidence(self) -> int:
        """
        Count total evidence files.
        
        Returns:
            Total count of evidence files
        """
        return self.db.query(ComplianceEvidence).count()
