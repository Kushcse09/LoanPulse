"""
File handling utilities for document and evidence storage.
"""

import os
import uuid
import shutil
from pathlib import Path
from typing import Optional, BinaryIO
from datetime import datetime

from fastapi import UploadFile

from app.config import get_settings


class FileHandler:
    """Utility class for file storage operations."""
    
    def __init__(self):
        self.settings = get_settings()
    
    async def save_document(
        self, 
        file: UploadFile, 
        loan_id: str,
        original_filename: Optional[str] = None
    ) -> str:
        """
        Save an uploaded loan document.
        
        Args:
            file: Uploaded file
            loan_id: Associated loan ID
            original_filename: Original filename (uses file.filename if not provided)
            
        Returns:
            Relative path to the saved file
        """
        filename = original_filename or file.filename
        safe_filename = self._generate_safe_filename(filename)
        
        # Create loan-specific directory
        loan_dir = self.settings.documents_path / loan_id
        loan_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = loan_dir / safe_filename
        
        # Save file
        await self._save_upload_file(file, file_path)
        
        # Return relative path
        return str(file_path.relative_to(Path(self.settings.STORAGE_PATH)))
    
    async def save_evidence(
        self, 
        file: UploadFile, 
        obligation_id: str,
        original_filename: Optional[str] = None
    ) -> str:
        """
        Save an uploaded compliance evidence file.
        
        Args:
            file: Uploaded file
            obligation_id: Associated obligation ID
            original_filename: Original filename (uses file.filename if not provided)
            
        Returns:
            Relative path to the saved file
        """
        filename = original_filename or file.filename
        safe_filename = self._generate_safe_filename(filename)
        
        # Create obligation-specific directory
        obligation_dir = self.settings.evidence_path / obligation_id
        obligation_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = obligation_dir / safe_filename
        
        # Save file
        await self._save_upload_file(file, file_path)
        
        # Return relative path
        return str(file_path.relative_to(Path(self.settings.STORAGE_PATH)))
    
    def get_full_path(self, relative_path: str) -> Path:
        """
        Get the full path for a stored file.
        
        Args:
            relative_path: Relative path from storage root
            
        Returns:
            Full path to the file
        """
        return Path(self.settings.STORAGE_PATH) / relative_path
    
    def delete_file(self, relative_path: str) -> bool:
        """
        Delete a stored file.
        
        Args:
            relative_path: Relative path from storage root
            
        Returns:
            True if file was deleted, False if not found
        """
        full_path = self.get_full_path(relative_path)
        if full_path.exists():
            full_path.unlink()
            return True
        return False
    
    def file_exists(self, relative_path: str) -> bool:
        """
        Check if a file exists.
        
        Args:
            relative_path: Relative path from storage root
            
        Returns:
            True if file exists
        """
        return self.get_full_path(relative_path).exists()
    
    def _generate_safe_filename(self, original_filename: str) -> str:
        """
        Generate a safe, unique filename.
        
        Args:
            original_filename: Original filename
            
        Returns:
            Safe filename with timestamp and UUID
        """
        # Get extension
        ext = Path(original_filename).suffix.lower()
        
        # Clean filename
        name = Path(original_filename).stem
        safe_name = "".join(c for c in name if c.isalnum() or c in "._- ")[:50]
        
        # Add timestamp and UUID for uniqueness
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        unique_id = str(uuid.uuid4())[:8]
        
        return f"{safe_name}_{timestamp}_{unique_id}{ext}"
    
    async def _save_upload_file(self, file: UploadFile, destination: Path) -> None:
        """
        Save an uploaded file to disk.
        
        Args:
            file: Uploaded file
            destination: Destination path
        """
        with open(destination, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Reset file position for potential re-reads
        await file.seek(0)


# Global instance
file_handler = FileHandler()
