"""
FastAPI Application Entry Point for LoanPulse Desk
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.database import init_db
from app.utils.exceptions import LoanPulseException
from app.routes import (
    auth_router, users_router, loans_router, documents_router,
    obligations_router, covenants_router, compliance_router,
    alerts_router, audit_logs_router, reports_router
)

settings = get_settings()

# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Enterprise Loan Compliance Platform API",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware for Electron client
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
@app.exception_handler(LoanPulseException)
async def loanpulse_exception_handler(request: Request, exc: LoanPulseException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message, "errors": exc.details}
    )


# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize database on startup."""
    init_db()
    print(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION} started")
    print(f"📚 API docs available at /docs")


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "version": settings.APP_VERSION}


# Include routers
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(loans_router)
app.include_router(documents_router)
app.include_router(obligations_router)
app.include_router(covenants_router)
app.include_router(compliance_router)
app.include_router(alerts_router)
app.include_router(audit_logs_router)
app.include_router(reports_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
