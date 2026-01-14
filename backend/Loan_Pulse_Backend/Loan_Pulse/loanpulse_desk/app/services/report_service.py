"""
Report service for compliance reporting.
"""

from datetime import datetime, date, timedelta
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.loan import Loan, LoanStatus
from app.models.obligation import Obligation, ObligationStatus, ObligationType, RiskLevel
from app.models.loan_document import LoanDocument
from app.models.compliance_evidence import ComplianceEvidence
from app.models.alert import Alert, AlertType
from app.schemas.report import (
    ComplianceSummaryReport, LoanComplianceReport,
    ObligationStatusReport, AlertHistoryReport, ObligationSummary
)


class ReportService:
    """Service for generating compliance reports."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def generate_compliance_summary(self) -> ComplianceSummaryReport:
        """Generate overall compliance summary."""
        now = datetime.utcnow()
        today = date.today()
        
        # Loan counts
        total_loans = self.db.query(Loan).count()
        active_loans = self.db.query(Loan).filter(Loan.status == LoanStatus.ACTIVE).count()
        
        # Obligation counts
        total_obligations = self.db.query(Obligation).count()
        
        # By status
        by_status = {}
        for status in ObligationStatus:
            count = self.db.query(Obligation).filter(Obligation.status == status).count()
            by_status[status.value] = count
        
        # By type
        by_type = {}
        for ob_type in ObligationType:
            count = self.db.query(Obligation).filter(Obligation.type == ob_type).count()
            by_type[ob_type.value] = count
        
        # By risk
        by_risk = {}
        for risk in RiskLevel:
            count = self.db.query(Obligation).filter(Obligation.risk_level == risk).count()
            by_risk[risk.value] = count
        
        # Upcoming deadlines
        upcoming_7 = self.db.query(Obligation).filter(
            Obligation.status == ObligationStatus.PENDING,
            Obligation.due_date >= today,
            Obligation.due_date <= today + timedelta(days=7)
        ).count()
        
        upcoming_30 = self.db.query(Obligation).filter(
            Obligation.status == ObligationStatus.PENDING,
            Obligation.due_date >= today,
            Obligation.due_date <= today + timedelta(days=30)
        ).count()
        
        # Compliance rate
        closed = by_status.get("compliant", 0) + by_status.get("waived", 0)
        rate = (closed / total_obligations * 100) if total_obligations > 0 else 100.0
        
        return ComplianceSummaryReport(
            generated_at=now,
            total_loans=total_loans,
            active_loans=active_loans,
            total_obligations=total_obligations,
            obligations_by_status=by_status,
            obligations_by_type=by_type,
            obligations_by_risk=by_risk,
            upcoming_deadlines_7_days=upcoming_7,
            upcoming_deadlines_30_days=upcoming_30,
            compliance_rate=round(rate, 2),
            breach_count=by_status.get("breached", 0)
        )
    
    def generate_loan_report(self, loan_id: str) -> LoanComplianceReport:
        """Generate compliance report for a specific loan."""
        loan = self.db.query(Loan).filter(Loan.id == loan_id).first()
        if not loan:
            raise ValueError(f"Loan {loan_id} not found")
        
        obligations = self.db.query(Obligation).filter(Obligation.loan_id == loan_id).all()
        docs_count = self.db.query(LoanDocument).filter(LoanDocument.loan_id == loan_id).count()
        evidence_count = self.db.query(ComplianceEvidence).join(Obligation).filter(
            Obligation.loan_id == loan_id
        ).count()
        
        summary = {}
        for status in ObligationStatus:
            summary[status.value] = sum(1 for o in obligations if o.status == status)
        
        closed = summary.get("compliant", 0) + summary.get("waived", 0)
        total = len(obligations)
        rate = (closed / total * 100) if total > 0 else 100.0
        
        obligation_list = [
            ObligationSummary(
                id=o.id, type=o.type, description=o.description,
                due_date=o.due_date, status=o.status, risk_level=o.risk_level
            ) for o in obligations
        ]
        
        return LoanComplianceReport(
            generated_at=datetime.utcnow(),
            loan_id=loan.id, borrower=loan.borrower, lender=loan.lender,
            currency=loan.currency, amount=float(loan.amount),
            start_date=loan.start_date, maturity_date=loan.maturity_date,
            status=loan.status, total_obligations=total,
            obligations_summary=summary, compliance_rate=round(rate, 2),
            obligations=obligation_list, documents_count=docs_count,
            evidence_count=evidence_count
        )
