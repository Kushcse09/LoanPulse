"""
Pydantic Schemas for request/response validation
"""

from app.schemas.user import (
    UserCreate, UserUpdate, UserResponse, UserLogin, Token, TokenPayload
)
from app.schemas.loan import (
    LoanCreate, LoanUpdate, LoanResponse, LoanListResponse, LoanSummary
)
from app.schemas.loan_document import (
    LoanDocumentCreate, LoanDocumentResponse, DocumentParseRequest
)
from app.schemas.obligation import (
    ObligationCreate, ObligationUpdate, ObligationResponse, 
    ObligationStatusUpdate, UpcomingObligation
)
from app.schemas.covenant_metric import (
    CovenantMetricCreate, CovenantMetricUpdate, CovenantMetricResponse
)
from app.schemas.compliance_evidence import (
    ComplianceEvidenceCreate, ComplianceEvidenceResponse
)
from app.schemas.alert import (
    AlertCreate, AlertResponse, AlertUpdate
)
from app.schemas.audit_log import (
    AuditLogResponse, AuditLogQuery
)
from app.schemas.report import (
    ComplianceSummaryReport, LoanComplianceReport, 
    ObligationStatusReport, AlertHistoryReport
)

__all__ = [
    # User
    "UserCreate", "UserUpdate", "UserResponse", "UserLogin", "Token", "TokenPayload",
    # Loan
    "LoanCreate", "LoanUpdate", "LoanResponse", "LoanListResponse", "LoanSummary",
    # Document
    "LoanDocumentCreate", "LoanDocumentResponse", "DocumentParseRequest",
    # Obligation
    "ObligationCreate", "ObligationUpdate", "ObligationResponse", 
    "ObligationStatusUpdate", "UpcomingObligation",
    # Covenant
    "CovenantMetricCreate", "CovenantMetricUpdate", "CovenantMetricResponse",
    # Evidence
    "ComplianceEvidenceCreate", "ComplianceEvidenceResponse",
    # Alert
    "AlertCreate", "AlertResponse", "AlertUpdate",
    # Audit
    "AuditLogResponse", "AuditLogQuery",
    # Report
    "ComplianceSummaryReport", "LoanComplianceReport", 
    "ObligationStatusReport", "AlertHistoryReport",
]
