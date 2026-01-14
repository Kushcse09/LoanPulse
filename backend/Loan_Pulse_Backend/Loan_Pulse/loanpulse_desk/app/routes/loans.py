"""
Loan management routes.
"""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.loan_service import LoanService
from app.services.audit_service import AuditService
from app.schemas.loan import LoanCreate, LoanUpdate, LoanResponse, LoanListResponse, LoanSummary
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.models.loan import LoanStatus
from app.utils.exceptions import NotFoundException

router = APIRouter(prefix="/api/v1/loans", tags=["Loans"])


@router.get("", response_model=LoanListResponse)
def list_loans(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: Optional[LoanStatus] = None,
    borrower: Optional[str] = None,
    lender: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all loans with filtering and pagination."""
    service = LoanService(db)
    skip = (page - 1) * page_size
    
    loans = service.get_all(skip=skip, limit=page_size, status=status, borrower=borrower, lender=lender, search=search)
    total = service.count(status=status, borrower=borrower, lender=lender, search=search)
    pages = (total + page_size - 1) // page_size
    
    return LoanListResponse(items=loans, total=total, page=page, page_size=page_size, pages=pages)


@router.post("", response_model=LoanResponse, status_code=201)
def create_loan(
    loan_data: LoanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new loan."""
    service = LoanService(db)
    loan = service.create(loan_data, current_user.id)
    
    AuditService(db).log(
        user_id=current_user.id, action="CREATE",
        entity_type="Loan", entity_id=loan.id,
        details={"borrower": loan.borrower, "amount": str(loan.amount)}
    )
    return loan


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan(loan_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Get loan by ID."""
    try:
        return LoanService(db).get_by_id(loan_id)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.put("/{loan_id}", response_model=LoanResponse)
def update_loan(loan_id: str, loan_data: LoanUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Update a loan."""
    try:
        service = LoanService(db)
        loan = service.update(loan_id, loan_data)
        AuditService(db).log(user_id=current_user.id, action="UPDATE", entity_type="Loan", entity_id=loan_id, details=loan_data.model_dump(exclude_unset=True))
        return loan
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete("/{loan_id}")
def delete_loan(loan_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Delete a loan."""
    try:
        LoanService(db).delete(loan_id)
        AuditService(db).log(user_id=current_user.id, action="DELETE", entity_type="Loan", entity_id=loan_id)
        return {"message": "Loan deleted successfully"}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.get("/{loan_id}/summary", response_model=LoanSummary)
def get_loan_summary(loan_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    """Get loan compliance summary."""
    try:
        return LoanService(db).get_summary(loan_id)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)
