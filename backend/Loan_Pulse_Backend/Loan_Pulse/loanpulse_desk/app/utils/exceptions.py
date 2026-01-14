"""
Custom exceptions for the LoanPulse application.
"""

from typing import Optional, Dict, Any


class LoanPulseException(Exception):
    """Base exception for LoanPulse application."""
    
    def __init__(
        self, 
        message: str, 
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class NotFoundException(LoanPulseException):
    """Exception raised when a resource is not found."""
    
    def __init__(self, resource: str, identifier: str):
        super().__init__(
            message=f"{resource} with identifier '{identifier}' not found",
            status_code=404,
            details={"resource": resource, "identifier": identifier}
        )


class ValidationException(LoanPulseException):
    """Exception raised for validation errors."""
    
    def __init__(self, message: str, field: Optional[str] = None):
        super().__init__(
            message=message,
            status_code=422,
            details={"field": field} if field else {}
        )


class AuthenticationException(LoanPulseException):
    """Exception raised for authentication failures."""
    
    def __init__(self, message: str = "Authentication failed"):
        super().__init__(
            message=message,
            status_code=401
        )


class AuthorizationException(LoanPulseException):
    """Exception raised for authorization failures."""
    
    def __init__(self, message: str = "Access denied"):
        super().__init__(
            message=message,
            status_code=403
        )


class FileStorageException(LoanPulseException):
    """Exception raised for file storage errors."""
    
    def __init__(self, message: str, filename: Optional[str] = None):
        super().__init__(
            message=message,
            status_code=500,
            details={"filename": filename} if filename else {}
        )
