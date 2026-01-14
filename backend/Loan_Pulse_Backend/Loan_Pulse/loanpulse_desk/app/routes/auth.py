"""
Authentication routes.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.user_service import UserService
from app.services.audit_service import AuditService
from app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from app.auth.jwt_handler import create_access_token, create_refresh_token, verify_token
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.utils.exceptions import AuthenticationException, ValidationException

router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    try:
        service = UserService(db)
        user = service.create(user_data)
        
        # Log action
        AuditService(db).log(
            user_id=user.id, action="REGISTER",
            entity_type="User", entity_id=user.id
        )
        return user
    except ValidationException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)


@router.post("/login", response_model=Token)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """Authenticate user and return tokens."""
    try:
        service = UserService(db)
        user = service.authenticate(credentials.email, credentials.password)
        
        access_token = create_access_token(user.id, {"role": user.role.value})
        refresh_token = create_refresh_token(user.id)
        
        AuditService(db).log(
            user_id=user.id, action="LOGIN",
            entity_type="User", entity_id=user.id
        )
        
        return Token(access_token=access_token, refresh_token=refresh_token)
    except AuthenticationException as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)


@router.post("/refresh", response_model=Token)
def refresh_token(refresh_token: str, db: Session = Depends(get_db)):
    """Refresh access token using refresh token."""
    payload = verify_token(refresh_token, token_type="refresh")
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    
    user_id = payload.get("sub")
    user = db.query(User).filter(User.id == user_id).first()
    if not user or not user.is_active:
        raise HTTPException(status_code=401, detail="User not found or inactive")
    
    access_token = create_access_token(user.id, {"role": user.role.value})
    new_refresh = create_refresh_token(user.id)
    
    return Token(access_token=access_token, refresh_token=new_refresh)


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_active_user)):
    """Get current user information."""
    return current_user
