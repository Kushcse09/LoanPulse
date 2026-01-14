"""
Document service for loan document management.
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from fastapi import UploadFile

from app.models.loan_document import LoanDocument
from app.utils.exceptions import NotFoundException
from app.utils.file_handler import file_handler


class DocumentService:
    """Service for document-related operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, document_id: str) -> LoanDocument:
        """
        Get document by ID.
        
        Args:
            document_id: Document's unique identifier
            
        Returns:
            LoanDocument instance
            
        Raises:
            NotFoundException: If document not found
        """
        document = self.db.query(LoanDocument).filter(LoanDocument.id == document_id).first()
        if not document:
            raise NotFoundException("Document", document_id)
        return document
    
    def get_by_loan(self, loan_id: str) -> List[LoanDocument]:
        """
        Get all documents for a loan.
        
        Args:
            loan_id: Loan's unique identifier
            
        Returns:
            List of LoanDocument instances
        """
        return self.db.query(LoanDocument).filter(
            LoanDocument.loan_id == loan_id
        ).order_by(LoanDocument.upload_date.desc()).all()
    
    async def upload(
        self, 
        loan_id: str, 
        file: UploadFile, 
        uploaded_by: str
    ) -> LoanDocument:
        """
        Upload a new document.
        
        Args:
            loan_id: Associated loan ID
            file: Uploaded file
            uploaded_by: ID of the user uploading
            
        Returns:
            Created LoanDocument instance
        """
        # Save file to storage
        file_path = await file_handler.save_document(file, loan_id, file.filename)
        
        # Create document record
        document = LoanDocument(
            loan_id=loan_id,
            filename=file.filename,
            file_path=file_path,
            uploaded_by=uploaded_by
        )
        
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        
        return document
    
    def update_parsed_text(self, document_id: str, parsed_text: str) -> LoanDocument:
        """
        Update the parsed text for a document.
        
        Args:
            document_id: Document's unique identifier
            parsed_text: Extracted text content
            
        Returns:
            Updated LoanDocument instance
        """
        document = self.get_by_id(document_id)
        document.parsed_text = parsed_text
        
        self.db.commit()
        self.db.refresh(document)
        
        return document
    
    def delete(self, document_id: str) -> bool:
        """
        Delete a document.
        
        Args:
            document_id: Document's unique identifier
            
        Returns:
            True if deleted
        """
        document = self.get_by_id(document_id)
        
        # Delete file from storage
        file_handler.delete_file(document.file_path)
        
        # Delete database record
        self.db.delete(document)
        self.db.commit()
        
        return True
    
    def get_file_path(self, document_id: str) -> str:
        """
        Get the full file path for downloading.
        
        Args:
            document_id: Document's unique identifier
            
        Returns:
            Full path to the file
        """
        document = self.get_by_id(document_id)
        return str(file_handler.get_full_path(document.file_path))
    
    def parse_document(self, document_id: str) -> str:
        """
        Parse document text (placeholder for actual implementation).
        
        In a real implementation, this would use OCR or document parsing
        libraries to extract text from PDF, Word, etc.
        
        Args:
            document_id: Document's unique identifier
            
        Returns:
            Extracted text content
        """
        document = self.get_by_id(document_id)
        
        # Placeholder: In production, integrate with document parsing library
        # For example: PyPDF2, python-docx, or cloud OCR services
        parsed_text = f"[Parsed content from {document.filename}]"
        
        # Update document with parsed text
        self.update_parsed_text(document_id, parsed_text)
        
        return parsed_text
