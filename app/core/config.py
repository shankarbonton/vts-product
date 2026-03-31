import secrets
from typing import Any, Dict, List, Optional, Union

from pydantic import AnyHttpUrl, EmailStr, validator
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "DEFAULT_SECRET_KEY_CHANGE_IN_PROD"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    
    PROJECT_NAME: str = "VTS Platform"
    
    # Platform (central admin) database — manages tenants and routing
    PLATFORM_DATABASE_URL: str = "postgresql+asyncpg://postgres:root@localhost:5432/vts_platform"
    
    # Default/fallback operational database URL (used in development)
    DATABASE_URL: str = "postgresql+asyncpg://postgres:root@localhost:5432/vts"

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
