"""
API Routes
"""

from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.loans import router as loans_router
from app.routes.documents import router as documents_router
from app.routes.obligations import router as obligations_router
from app.routes.covenants import router as covenants_router
from app.routes.compliance import router as compliance_router
from app.routes.alerts import router as alerts_router
from app.routes.audit_logs import router as audit_logs_router
from app.routes.reports import router as reports_router

__all__ = [
    "auth_router",
    "users_router",
    "loans_router",
    "documents_router",
    "obligations_router",
    "covenants_router",
    "compliance_router",
    "alerts_router",
    "audit_logs_router",
    "reports_router",
]
