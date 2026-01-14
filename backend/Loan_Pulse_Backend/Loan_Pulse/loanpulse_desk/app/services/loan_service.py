"""
Loan service for loan management operations.
"""

from typing import Optional, List
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.loan import Loan, LoanStatus
from app.models.obligation import Obligation, ObligationStatus
from app.schemas.loan import LoanCreate, LoanUpdate, LoanSummary
from app.utils.exceptions import NotFoundException


class LoanService:
    """Service for loan-related operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, loan_id: str) -> Loan:
        """
        Get loan by ID.
        
        Args:
            loan_id: Loan's unique identifier
            
        Returns:
            Loan instance
            
        Raises:
            NotFoundException: If loan not found
        """
        loan = self.db.query(Loan).filter(Loan.id == loan_id).first()
        if not loan:
            raise NotFoundException("Loan", loan_id)
        return loan
    
    def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        status: Optional[LoanStatus] = None,
        borrower: Optional[str] = None,
        lender: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Loan]:
        """
        Get all loans with optional filtering.
        
        Args:
            skip: Number of records to skip
            limit: Maximum records to return
            status: Filter by loan status
            borrower: Filter by borrower name
            lender: Filter by lender name
            search: Search in borrower and lender names
            
        Returns:
            List of Loan instances
        """
        query = self.db.query(Loan)
        
        if status:
            query = query.filter(Loan.status == status)
        
        if borrower:
            query = query.filter(Loan.borrower.ilike(f"%{borrower}%"))
        
        if lender:
            query = query.filter(Loan.lender.ilike(f"%{lender}%"))
        
        if search:
            query = query.filter(
                or_(
                    Loan.borrower.ilike(f"%{search}%"),
                    Loan.lender.ilike(f"%{search}%")
                )
            )
        
        return query.order_by(Loan.created_at.desc()).offset(skip).limit(limit).all()
    
    def count(
        self,
        status: Optional[LoanStatus] = None,
        borrower: Optional[str] = None,
        lender: Optional[str] = None,
        search: Optional[str] = None
    ) -> int:
        """
        Count loans with optional filtering.
        """
        query = self.db.query(Loan)
        
        if status:
            query = query.filter(Loan.status == status)
        
        if borrower:
            query = query.filter(Loan.borrower.ilike(f"%{borrower}%"))
        
        if lender:
            query = query.filter(Loan.lender.ilike(f"%{lender}%"))
        
        if search:
            query = query.filter(
                or_(
                    Loan.borrower.ilike(f"%{search}%"),
                    Loan.lender.ilike(f"%{search}%")
                )
            )
        
        return query.count()
    
    def create(self, loan_data: LoanCreate, created_by: str) -> Loan:
        """
        Create a new loan.
        
        Args:
            loan_data: Loan creation data
            created_by: ID of the user creating the loan
            
        Returns:
            Created Loan instance
        """
        loan = Loan(
            borrower=loan_data.borrower,
            lender=loan_data.lender,
            currency=loan_data.currency,
            amount=loan_data.amount,
            start_date=loan_data.start_date,
            maturity_date=loan_data.maturity_date,
            created_by=created_by
        )
        
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        
        return loan
    
    def update(self, loan_id: str, loan_data: LoanUpdate) -> Loan:
        """
        Update a loan.
        
        Args:
            loan_id: Loan's unique identifier
            loan_data: Loan update data
            
        Returns:
            Updated Loan instance
        """
        loan = self.get_by_id(loan_id)
        
        update_data = loan_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(loan, field, value)
        
        self.db.commit()
        self.db.refresh(loan)
        
        return loan
    
    def delete(self, loan_id: str) -> bool:
        """
        Delete a loan.
        
        Args:
            loan_id: Loan's unique identifier
            
        Returns:
            True if deleted
        """
        loan = self.get_by_id(loan_id)
        self.db.delete(loan)
        self.db.commit()
        return True
    
    def get_summary(self, loan_id: str) -> LoanSummary:
        """
        Get compliance summary for a loan.
        
        Args:
            loan_id: Loan's unique identifier
            
        Returns:
            LoanSummary with compliance statistics
        """
        loan = self.get_by_id(loan_id)
        
        # Get obligation statistics
        obligations = self.db.query(Obligation).filter(Obligation.loan_id == loan_id).all()
        
        total = len(obligations)
        pending = sum(1 for o in obligations if o.status == ObligationStatus.PENDING)
        compliant = sum(1 for o in obligations if o.status == ObligationStatus.COMPLIANT)
        breached = sum(1 for o in obligations if o.status == ObligationStatus.BREACHED)
        waived = sum(1 for o in obligations if o.status == ObligationStatus.WAIVED)
        
        # Count upcoming deadlines (within 30 days)
        today = date.today()
        upcoming = sum(
            1 for o in obligations 
            if o.status == ObligationStatus.PENDING 
            and o.due_date >= today 
            and (o.due_date - today).days <= 30
        )
        
        # Calculate compliance rate
        closed_count = compliant + waived
        compliance_rate = (closed_count / total * 100) if total > 0 else 100.0
        
        return LoanSummary(
            loan_id=loan.id,
            borrower=loan.borrower,
            lender=loan.lender,
            status=loan.status,
            total_obligations=total,
            pending_obligations=pending,
            compliant_obligations=compliant,
            breached_obligations=breached,
            waived_obligations=waived,
            upcoming_deadlines=upcoming,
            compliance_rate=round(compliance_rate, 2)
        )
