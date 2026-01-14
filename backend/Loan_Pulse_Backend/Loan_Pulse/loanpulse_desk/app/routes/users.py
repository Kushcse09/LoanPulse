"""
User management routes.
"""

from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.user_service import UserService
from app.services.audit_service import AuditService
from app.schemas.user import UserResponse, UserUpdate
from app.auth.dependencies import get_current_active_user, require_role
from app.models.user import User, UserRole
from app.utils.exceptions import NotFoundException

router = APIRouter(prefix="/api/v1/users", tags=["Users"])


@router.get("", response_model=List[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 100,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    """List all users (admin only)."""
    service = UserService(db)
    return service.get_all(skip=skip, limit=limit, is_active=is_active)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get user by ID."""
    try:
        service = UserService(db)
        return service.get_by_id(user_id)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: str,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update user profile."""
    # Users can only update themselves unless admin
    if current_user.id != user_id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Can only update your own profile")
    
    try:
        service = UserService(db)
        user = service.update(user_id, user_data)
        
        AuditService(db).log(
            user_id=current_user.id, action="UPDATE",
            entity_type="User", entity_id=user_id,
            details=user_data.model_dump(exclude_unset=True)
        )
        return user
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete("/{user_id}", response_model=UserResponse)
def deactivate_user(
    user_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    """Deactivate a user (admin only)."""
    try:
        service = UserService(db)
        user = service.deactivate(user_id)
        
        AuditService(db).log(
            user_id=current_user.id, action="DEACTIVATE",
            entity_type="User", entity_id=user_id
        )
        return user
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=e.message)
