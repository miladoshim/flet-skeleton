
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[3] / ".env")


class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "Flet Skeleton")
    APP_ENV: str = os.getenv("APP_ENV", "development")
    DEBUG: bool = os.getenv("DEBUG", "true").lower() == "true"

    API_BASE_URL: str = os.getenv(
        "API_BASE_URL",
        "http://127.0.0.1:8000/api",
    )


settings = Settings()
