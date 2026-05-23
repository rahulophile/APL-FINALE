from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    environment: str = "development"
    gemini_api_key: str
    firebase_credentials_path: Optional[str] = None
    openweather_api_key: str = "dummy_key" # Can be optional
    fernet_key: str
    firebase_project_id: Optional[str] = None
    
    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
