import os
from typing import List

# Use pydantic-settings if installed, otherwise fallback to pydantic.BaseModel + dotenv
try:
    from pydantic_settings import BaseSettings
except ImportError:
    from pydantic import BaseModel as BaseSettings
    from dotenv import load_dotenv
    load_dotenv()

class Settings(BaseSettings):
    # App
    APP_ENV: str = os.getenv("APP_ENV", "production")
    APP_NAME: str = "Shortify AI"
    APP_URL: str = os.getenv("APP_URL", "http://localhost:3000")
    API_URL: str = os.getenv("API_URL", "http://localhost:8000")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7")
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000", "https://shortify.ai"]

    # Database (Neon PostgreSQL Cloud / Local)
    _raw_db = os.getenv(
        "DATABASE_URL",
        "postgresql://neondb_owner:npg_NOvwb82zjyAQ@ep-still-night-besxtjpt-pooler.c-9.us-east-2.aws.neon.tech/neondb"
    )
    _clean_db = _raw_db.split("?")[0]
    DATABASE_URL: str = (
        _clean_db.replace("postgresql://", "postgresql+asyncpg://", 1)
        if not _clean_db.startswith("postgresql+asyncpg://")
        else _clean_db
    )
    DATABASE_SYNC_URL: str = os.getenv(
        "DATABASE_SYNC_URL",
        _clean_db.replace("postgresql+asyncpg://", "postgresql://", 1) + ("?sslmode=require" if "neon.tech" in _clean_db else "")
    )

    # Redis & Celery
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    CELERY_BROKER_URL: str = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/1")
    CELERY_RESULT_BACKEND: str = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/2")

    # Authentication (Clerk)
    CLERK_SECRET_KEY: str = os.getenv("CLERK_SECRET_KEY", "sk_test_placeholder")
    CLERK_PEM_PUBLIC_KEY: str = os.getenv("CLERK_PEM_PUBLIC_KEY", "")

    # S3 / MinIO Storage
    STORAGE_BACKEND: str = os.getenv("STORAGE_BACKEND", "local")
    S3_ENDPOINT_URL: str = os.getenv("S3_ENDPOINT_URL", "http://localhost:9000")
    S3_ACCESS_KEY_ID: str = os.getenv("S3_ACCESS_KEY_ID", "minioadmin")
    S3_SECRET_ACCESS_KEY: str = os.getenv("S3_SECRET_ACCESS_KEY", "minioadmin")
    S3_BUCKET_NAME: str = os.getenv("S3_BUCKET_NAME", "shortify-media")
    S3_REGION: str = os.getenv("S3_REGION", "us-east-1")
    LOCAL_STORAGE_DIR: str = os.path.join(os.getcwd(), "storage")

    # AI Models
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    WHISPER_MODEL_SIZE: str = os.getenv("WHISPER_MODEL_SIZE", "large-v3")
    WHISPER_DEVICE: str = os.getenv("WHISPER_DEVICE", "cuda")
    WHISPER_COMPUTE_TYPE: str = os.getenv("WHISPER_COMPUTE_TYPE", "float16")

    # Viral Scoring Weights
    WEIGHT_RETENTION: float = 0.30
    WEIGHT_CURIOSITY: float = 0.15
    WEIGHT_EMOTION: float = 0.15
    WEIGHT_SURPRISE: float = 0.10
    WEIGHT_VISUAL: float = 0.10
    WEIGHT_STORYTELLING: float = 0.10
    WEIGHT_EDUCATIONAL: float = 0.10
    VIRAL_SCORE_THRESHOLD: float = 85.0

    # Video Engine
    TEMP_DIR: str = os.path.join(os.getcwd(), "temp_media")
    MAX_SHORT_DURATION_SEC: int = 30
    MIN_SHORT_DURATION_SEC: int = 20
    DEFAULT_RESOLUTION_WIDTH: int = 1080
    DEFAULT_RESOLUTION_HEIGHT: int = 1920

    # Stripe
    STRIPE_SECRET_KEY: str = os.getenv("STRIPE_SECRET_KEY", "sk_test_placeholder")
    STRIPE_WEBHOOK_SECRET: str = os.getenv("STRIPE_WEBHOOK_SECRET", "whsec_placeholder")

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()

os.makedirs(settings.LOCAL_STORAGE_DIR, exist_ok=True)
os.makedirs(settings.TEMP_DIR, exist_ok=True)
