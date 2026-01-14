"""
Application configuration management using pydantic-settings.
"""

from pydantic_settings import BaseSettings
from functools import lru_cache
from pathlib import Path


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    DATABASE_URL: str = "sqlite:///./loanpulse.db"
    
    # JWT Configuration
    JWT_SECRET_KEY: str = "your-super-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # File Storage
    STORAGE_PATH: str = "./storage"
    MAX_UPLOAD_SIZE_MB: int = 50
    
    # Application
    APP_NAME: str = "LoanPulse Desk"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
    
    @property
    def documents_path(self) -> Path:
        """Path for storing loan documents."""
        path = Path(self.STORAGE_PATH) / "documents"
        path.mkdir(parents=True, exist_ok=True)
        return path
    
    @property
    def evidence_path(self) -> Path:
        """Path for storing compliance evidence files."""
        path = Path(self.STORAGE_PATH) / "evidence"
        path.mkdir(parents=True, exist_ok=True)
        return path
    
    @property
    def max_upload_bytes(self) -> int:
        """Maximum upload size in bytes."""
        return self.MAX_UPLOAD_SIZE_MB * 1024 * 1024


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
