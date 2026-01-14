"""
Report generation routes.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.report_service import ReportService
from app.schemas.report import ComplianceSummaryReport, LoanComplianceReport
from app.auth.dependencies import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/api/v1/reports", tags=["Reports"])


@router.get("/compliance-summary", response_model=ComplianceSummaryReport)
def get_compliance_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Generate overall compliance summary report."""
    return ReportService(db).generate_compliance_summary()


@router.get("/loan/{loan_id}/compliance", response_model=LoanComplianceReport)
def get_loan_compliance_report(
    loan_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Generate compliance report for a specific loan."""
    try:
        return ReportService(db).generate_loan_report(loan_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
