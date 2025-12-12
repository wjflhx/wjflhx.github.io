from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # MongoDB settings
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "fullstack_app"
    
    # API settings
    api_title: str = "Full Stack API"
    api_description: str = "A full stack application with FastAPI backend"
    api_version: str = "1.0.0"
    
    # CORS settings
    cors_origins: list = ["http://localhost:3000", "http://frontend:3000"]
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
