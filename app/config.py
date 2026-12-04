import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(case_sensitive=True)

    APP_NAME: str = "Online Auksion Tizimi"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    # Database config: defaults to SQLite if DATABASE_URL not set
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./auction.db"
    )
    
    # Server host & port
    PORT: int = int(os.getenv("PORT", "8000"))
    HOST: str = os.getenv("HOST", "0.0.0.0")
    
    # Project Authors
    AUTHORS: list[str] = ["Valiyev Jahongir", "Xaitqulov Baxtiyor"]
    COURSE: str = "DevOps Basics"


settings = Settings()
