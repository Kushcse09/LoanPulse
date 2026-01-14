"""
User service for authentication and user management.
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.models.user import User, UserRole
from app.schemas.user import UserCreate, UserUpdate
from app.utils.exceptions import NotFoundException, AuthenticationException, ValidationException

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService:
    """Service for user-related operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, user_id: str) -> User:
        """
        Get user by ID.
        
        Args:
            user_id: User's unique identifier
            
        Returns:
            User instance
            
        Raises:
            NotFoundException: If user not found
        """
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundException("User", user_id)
        return user
    
    def get_by_email(self, email: str) -> Optional[User]:
        """
        Get user by email address.
        
        Args:
            email: User's email address
            
        Returns:
            User instance or None
        """
        return self.db.query(User).filter(User.email == email).first()
    
    def get_all(
        self, 
        skip: int = 0, 
        limit: int = 100,
        is_active: Optional[bool] = None
    ) -> List[User]:
        """
        Get all users with optional filtering.
        
        Args:
            skip: Number of records to skip
            limit: Maximum records to return
            is_active: Filter by active status
            
        Returns:
            List of User instances
        """
        query = self.db.query(User)
        
        if is_active is not None:
            query = query.filter(User.is_active == is_active)
        
        return query.offset(skip).limit(limit).all()
    
    def create(self, user_data: UserCreate) -> User:
        """
        Create a new user.
        
        Args:
            user_data: User creation data
            
        Returns:
            Created User instance
            
        Raises:
            ValidationException: If email already exists
        """
        # Check if email already exists
        existing = self.get_by_email(user_data.email)
        if existing:
            raise ValidationException("Email already registered", "email")
        
        # Hash password
        hashed_password = pwd_context.hash(user_data.password)
        
        # Create user
        user = User(
            name=user_data.name,
            email=user_data.email,
            password_hash=hashed_password,
            role=user_data.role,
            organization=user_data.organization
        )
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        return user
    
    def update(self, user_id: str, user_data: UserUpdate) -> User:
        """
        Update a user.
        
        Args:
            user_id: User's unique identifier
            user_data: User update data
            
        Returns:
            Updated User instance
        """
        user = self.get_by_id(user_id)
        
        update_data = user_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        
        self.db.commit()
        self.db.refresh(user)
        
        return user
    
    def deactivate(self, user_id: str) -> User:
        """
        Deactivate a user.
        
        Args:
            user_id: User's unique identifier
            
        Returns:
            Deactivated User instance
        """
        user = self.get_by_id(user_id)
        user.is_active = False
        
        self.db.commit()
        self.db.refresh(user)
        
        return user
    
    def authenticate(self, email: str, password: str) -> User:
        """
        Authenticate a user with email and password.
        
        Args:
            email: User's email address
            password: User's password
            
        Returns:
            Authenticated User instance
            
        Raises:
            AuthenticationException: If credentials are invalid
        """
        user = self.get_by_email(email)
        
        if not user:
            raise AuthenticationException("Invalid email or password")
        
        if not pwd_context.verify(password, user.password_hash):
            raise AuthenticationException("Invalid email or password")
        
        if not user.is_active:
            raise AuthenticationException("User account is deactivated")
        
        return user
    
    def count(self, is_active: Optional[bool] = None) -> int:
        """
        Count users.
        
        Args:
            is_active: Filter by active status
            
        Returns:
            Number of users
        """
        query = self.db.query(User)
        
        if is_active is not None:
            query = query.filter(User.is_active == is_active)
        
        return query.count()
