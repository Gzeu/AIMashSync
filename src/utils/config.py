"""Configuration management for AIMashSync"""

import os
from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings"""
    
    # API Keys
    openai_api_key: str = Field(default="", env="OPENAI_API_KEY")
    anthropic_api_key: str = Field(default="", env="ANTHROPIC_API_KEY")
    google_api_key: str = Field(default="", env="GOOGLE_API_KEY")
    
    # Database
    database_url: str = Field(default="sqlite:///./aimashsync.db", env="DATABASE_URL")
    vector_db_url: str = Field(default="http://localhost:6333", env="VECTOR_DB_URL")
    
    # Khoj Configuration
    khoj_url: str = Field(default="http://localhost:42110", env="KHOJ_URL")
    khoj_api_key: str = Field(default="", env="KHOJ_API_KEY")
    
    # n8n Configuration
    n8n_url: str = Field(default="http://localhost:5678", env="N8N_URL")
    n8n_api_key: str = Field(default="", env="N8N_API_KEY")
    
    # RD-Agent Configuration
    rd_agent_url: str = Field(default="http://localhost:8000", env="RD_AGENT_URL")
    rd_agent_api_key: str = Field(default="", env="RD_AGENT_API_KEY")
    
    # Application Settings
    app_port: int = Field(default=3000, env="APP_PORT")
    app_host: str = Field(default="localhost", env="APP_HOST")
    debug: bool = Field(default=True, env="DEBUG")
    log_level: str = Field(default="info", env="LOG_LEVEL")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()