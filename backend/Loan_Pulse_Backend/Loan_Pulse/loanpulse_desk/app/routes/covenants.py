"""
Covenant metric routes.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.covenant_service import CovenantService
from app.services.audit_service import AuditService
from app.schemas.covenant_metric import CovenantMetricCreate, CovenantMetricUpdate, CovenantMetricResponse
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.utils.exceptions import NotFoundException

router = APIRouter(tags=["Covenant Metrics"])


@router.get("/api/v1/obligations/{obligation_id}/metrics", response_model=List[CovenantMetricResponse])
def list_metrics(
    obligation_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """List all metrics for an obligation."""
    service = CovenantService(db)
    metrics = service.get_by_obligation(obligation_id)
    return [service.to_response(m) for m in metrics]


@router.post("/api/v1/obligations/{obligation_id}/metrics", response_model=CovenantMetricResponse, status_code=201)
def create_metric(
    obligation_id: str,
    metric_data: CovenantMetricCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new covenant metric."""
    service = CovenantService(db)
    metric = service.create(obligation_id, metric_data)
    
    AuditService(db).log(
        user_id=current_user.id, action="CREATE",
        entity_type="CovenantMetric", entity_id=metric.id,
        details={"obligation_id": obligation_id, "metric_name": metric.metric_name}
    )
    return service.to_response(metric)


@router.put("/api/v1/metrics/{metric_id}", response_model=CovenantMetricResponse)
def update_metric(
    metric_id: str,
    metric_data: CovenantMetricUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update a covenant metric."""
    try:
        service = CovenantService(db)
        metric = service.update(metric_id, metric_data)
        AuditService(db).log(
            user_id=current_user.id, action="UPDATE",
            entity_type="CovenantMetric", entity_id=metric_id,
            details=metric_data.model_dump(exclude_unset=True)
        )
        return service.to_response(metric)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete("/api/v1/metrics/{metric_id}")
def delete_metric(
    metric_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a covenant metric."""
    try:
        CovenantService(db).delete(metric_id)
        AuditService(db).log(user_id=current_user.id, action="DELETE", entity_type="CovenantMetric", entity_id=metric_id)
        return {"message": "Metric deleted successfully"}
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)
