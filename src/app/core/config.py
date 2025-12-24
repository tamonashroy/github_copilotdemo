"""Configuration using environment variables and dotenv."""
from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    """Application settings loaded from environment."""

    database_url: str = os.getenv('DATABASE_URL', 'sqlite:///materials.db')
    app_env: str = os.getenv('APP_ENV', 'development')
    log_level: str = os.getenv('LOG_LEVEL', 'INFO')
    page_default_limit: int = int(os.getenv('PAGE_DEFAULT_LIMIT', '25'))
    page_max_limit: int = int(os.getenv('PAGE_MAX_LIMIT', '100'))


settings = Settings()
