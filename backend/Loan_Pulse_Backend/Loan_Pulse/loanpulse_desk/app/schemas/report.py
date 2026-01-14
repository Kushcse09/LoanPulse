"""
Report schemas for compliance reporting.
"""

from datetime import date, datetime
from typing import List, Dict, Any
from pydantic import BaseModel

from app.models.loan import LoanStatus
from app.models.obligation import ObligationStatus, ObligationType, RiskLevel


class ObligationSummary(BaseModel):
    """Summary of an obligation for reports."""
    id: str
    type: ObligationType
    description: str
    due_date: date
    status: ObligationStatus
    risk_level: RiskLevel


class ComplianceSummaryReport(BaseModel):
    """Overall compliance summary report."""
    generated_at: datetime
    total_loans: int
    active_loans: int
    total_obligations: int
    obligations_by_status: Dict[str, int]
    obligations_by_type: Dict[str, int]
    obligations_by_risk: Dict[str, int]
    upcoming_deadlines_7_days: int
    upcoming_deadlines_30_days: int
    compliance_rate: float
    breach_count: int


class LoanComplianceReport(BaseModel):
    """Compliance report for a specific loan."""
    generated_at: datetime
    loan_id: str
    borrower: str
    lender: str
    currency: str
    amount: float
    start_date: date
    maturity_date: date
    status: LoanStatus
    total_obligations: int
    obligations_summary: Dict[str, int]
    compliance_rate: float
    obligations: List[ObligationSummary]
    documents_count: int
    evidence_count: int


class ObligationStatusReport(BaseModel):
    """Report on obligations status across all loans."""
    generated_at: datetime
    total_obligations: int
    by_status: Dict[str, List[Dict[str, Any]]]
    by_type: Dict[str, List[Dict[str, Any]]]
    overdue_obligations: List[Dict[str, Any]]
    high_risk_obligations: List[Dict[str, Any]]


class AlertHistoryReport(BaseModel):
    """Report on alert history."""
    generated_at: datetime
    total_alerts: int
    sent_alerts: int
    pending_alerts: int
    alerts_by_type: Dict[str, int]
    recent_alerts: List[Dict[str, Any]]
