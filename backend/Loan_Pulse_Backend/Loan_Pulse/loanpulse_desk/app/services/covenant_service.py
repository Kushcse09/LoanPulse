"""
Covenant service for covenant metric management.
"""

from typing import Optional, List
from decimal import Decimal
from sqlalchemy.orm import Session

from app.models.covenant_metric import CovenantMetric
from app.schemas.covenant_metric import CovenantMetricCreate, CovenantMetricUpdate, CovenantMetricResponse
from app.utils.exceptions import NotFoundException


class CovenantService:
    """Service for covenant metric operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, metric_id: str) -> CovenantMetric:
        """
        Get covenant metric by ID.
        
        Args:
            metric_id: Metric's unique identifier
            
        Returns:
            CovenantMetric instance
            
        Raises:
            NotFoundException: If metric not found
        """
        metric = self.db.query(CovenantMetric).filter(CovenantMetric.id == metric_id).first()
        if not metric:
            raise NotFoundException("CovenantMetric", metric_id)
        return metric
    
    def get_by_obligation(self, obligation_id: str) -> List[CovenantMetric]:
        """
        Get all metrics for an obligation.
        
        Args:
            obligation_id: Obligation's unique identifier
            
        Returns:
            List of CovenantMetric instances
        """
        return self.db.query(CovenantMetric).filter(
            CovenantMetric.obligation_id == obligation_id
        ).all()
    
    def create(self, obligation_id: str, metric_data: CovenantMetricCreate) -> CovenantMetric:
        """
        Create a new covenant metric.
        
        Args:
            obligation_id: Associated obligation ID
            metric_data: Metric creation data
            
        Returns:
            Created CovenantMetric instance
        """
        metric = CovenantMetric(
            obligation_id=obligation_id,
            metric_name=metric_data.metric_name,
            threshold=metric_data.threshold,
            current_value=metric_data.current_value
        )
        
        self.db.add(metric)
        self.db.commit()
        self.db.refresh(metric)
        
        return metric
    
    def update(self, metric_id: str, metric_data: CovenantMetricUpdate) -> CovenantMetric:
        """
        Update a covenant metric.
        
        Args:
            metric_id: Metric's unique identifier
            metric_data: Metric update data
            
        Returns:
            Updated CovenantMetric instance
        """
        metric = self.get_by_id(metric_id)
        
        update_data = metric_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(metric, field, value)
        
        self.db.commit()
        self.db.refresh(metric)
        
        return metric
    
    def update_value(self, metric_id: str, current_value: Decimal) -> CovenantMetric:
        """
        Update the current value of a metric.
        
        Args:
            metric_id: Metric's unique identifier
            current_value: New current value
            
        Returns:
            Updated CovenantMetric instance
        """
        metric = self.get_by_id(metric_id)
        metric.current_value = current_value
        
        self.db.commit()
        self.db.refresh(metric)
        
        return metric
    
    def delete(self, metric_id: str) -> bool:
        """
        Delete a covenant metric.
        
        Args:
            metric_id: Metric's unique identifier
            
        Returns:
            True if deleted
        """
        metric = self.get_by_id(metric_id)
        self.db.delete(metric)
        self.db.commit()
        return True
    
    def check_breach(self, metric: CovenantMetric) -> bool:
        """
        Check if a metric is in breach.
        
        This is a simplified check. In production, you might need more
        sophisticated logic based on metric type (minimum, maximum, etc.)
        
        Args:
            metric: CovenantMetric to check
            
        Returns:
            True if metric is breached
        """
        if metric.current_value is None:
            return False
        
        # Simplified: assumes threshold is a minimum value
        return metric.current_value < metric.threshold
    
    def to_response(self, metric: CovenantMetric) -> CovenantMetricResponse:
        """
        Convert metric to response schema with breach status.
        
        Args:
            metric: CovenantMetric instance
            
        Returns:
            CovenantMetricResponse with breach status
        """
        return CovenantMetricResponse(
            id=metric.id,
            obligation_id=metric.obligation_id,
            metric_name=metric.metric_name,
            threshold=metric.threshold,
            current_value=metric.current_value,
            last_updated=metric.last_updated,
            is_breached=self.check_breach(metric)
        )
