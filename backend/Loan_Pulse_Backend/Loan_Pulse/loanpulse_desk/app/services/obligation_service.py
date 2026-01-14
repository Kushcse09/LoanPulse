"""
Obligation service for compliance obligation management.
"""

from typing import Optional, List
from datetime import date, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models.obligation import Obligation, ObligationStatus, ObligationType, RiskLevel
from app.models.loan import Loan
from app.schemas.obligation import ObligationCreate, ObligationUpdate, UpcomingObligation
from app.utils.exceptions import NotFoundException


class ObligationService:
    """Service for obligation-related operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, obligation_id: str) -> Obligation:
        """
        Get obligation by ID.
        
        Args:
            obligation_id: Obligation's unique identifier
            
        Returns:
            Obligation instance
            
        Raises:
            NotFoundException: If obligation not found
        """
        obligation = self.db.query(Obligation).filter(Obligation.id == obligation_id).first()
        if not obligation:
            raise NotFoundException("Obligation", obligation_id)
        return obligation
    
    def get_by_loan(
        self,
        loan_id: str,
        status: Optional[ObligationStatus] = None,
        obligation_type: Optional[ObligationType] = None
    ) -> List[Obligation]:
        """
        Get all obligations for a loan.
        
        Args:
            loan_id: Loan's unique identifier
            status: Filter by status
            obligation_type: Filter by type
            
        Returns:
            List of Obligation instances
        """
        query = self.db.query(Obligation).filter(Obligation.loan_id == loan_id)
        
        if status:
            query = query.filter(Obligation.status == status)
        
        if obligation_type:
            query = query.filter(Obligation.type == obligation_type)
        
        return query.order_by(Obligation.due_date.asc()).all()
    
    def create(self, loan_id: str, obligation_data: ObligationCreate) -> Obligation:
        """
        Create a new obligation.
        
        Args:
            loan_id: Associated loan ID
            obligation_data: Obligation creation data
            
        Returns:
            Created Obligation instance
        """
        obligation = Obligation(
            loan_id=loan_id,
            type=obligation_data.type,
            description=obligation_data.description,
            due_date=obligation_data.due_date,
            frequency=obligation_data.frequency,
            risk_level=obligation_data.risk_level
        )
        
        self.db.add(obligation)
        self.db.commit()
        self.db.refresh(obligation)
        
        return obligation
    
    def update(self, obligation_id: str, obligation_data: ObligationUpdate) -> Obligation:
        """
        Update an obligation.
        
        Args:
            obligation_id: Obligation's unique identifier
            obligation_data: Obligation update data
            
        Returns:
            Updated Obligation instance
        """
        obligation = self.get_by_id(obligation_id)
        
        update_data = obligation_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(obligation, field, value)
        
        self.db.commit()
        self.db.refresh(obligation)
        
        return obligation
    
    def update_status(
        self, 
        obligation_id: str, 
        status: ObligationStatus
    ) -> Obligation:
        """
        Update obligation status.
        
        Args:
            obligation_id: Obligation's unique identifier
            status: New status
            
        Returns:
            Updated Obligation instance
        """
        obligation = self.get_by_id(obligation_id)
        obligation.status = status
        
        self.db.commit()
        self.db.refresh(obligation)
        
        return obligation
    
    def delete(self, obligation_id: str) -> bool:
        """
        Delete an obligation.
        
        Args:
            obligation_id: Obligation's unique identifier
            
        Returns:
            True if deleted
        """
        obligation = self.get_by_id(obligation_id)
        self.db.delete(obligation)
        self.db.commit()
        return True
    
    def get_upcoming(
        self,
        days: int = 30,
        risk_level: Optional[RiskLevel] = None
    ) -> List[UpcomingObligation]:
        """
        Get upcoming deadlines across all loans.
        
        Args:
            days: Number of days to look ahead
            risk_level: Filter by risk level
            
        Returns:
            List of upcoming obligations with loan details
        """
        today = date.today()
        end_date = today + timedelta(days=days)
        
        query = self.db.query(Obligation, Loan).join(
            Loan, Obligation.loan_id == Loan.id
        ).filter(
            and_(
                Obligation.status == ObligationStatus.PENDING,
                Obligation.due_date >= today,
                Obligation.due_date <= end_date
            )
        )
        
        if risk_level:
            query = query.filter(Obligation.risk_level == risk_level)
        
        results = query.order_by(Obligation.due_date.asc()).all()
        
        upcoming = []
        for obligation, loan in results:
            days_remaining = (obligation.due_date - today).days
            upcoming.append(UpcomingObligation(
                id=obligation.id,
                loan_id=loan.id,
                borrower=loan.borrower,
                type=obligation.type,
                description=obligation.description,
                due_date=obligation.due_date,
                days_remaining=days_remaining,
                status=obligation.status,
                risk_level=obligation.risk_level
            ))
        
        return upcoming
    
    def get_overdue(self) -> List[Obligation]:
        """
        Get all overdue obligations.
        
        Returns:
            List of overdue Obligation instances
        """
        today = date.today()
        
        return self.db.query(Obligation).filter(
            and_(
                Obligation.status == ObligationStatus.PENDING,
                Obligation.due_date < today
            )
        ).order_by(Obligation.due_date.asc()).all()
    
    def count_by_status(self) -> dict:
        """
        Count obligations by status.
        
        Returns:
            Dictionary with status counts
        """
        result = {}
        for status in ObligationStatus:
            count = self.db.query(Obligation).filter(
                Obligation.status == status
            ).count()
            result[status.value] = count
        return result
    
    def count_by_type(self) -> dict:
        """
        Count obligations by type.
        
        Returns:
            Dictionary with type counts
        """
        result = {}
        for obligation_type in ObligationType:
            count = self.db.query(Obligation).filter(
                Obligation.type == obligation_type
            ).count()
            result[obligation_type.value] = count
        return result
