import os
import sys
import asyncio
from pathlib import Path
from contextlib import asynccontextmanager

if sys.platform == "win32":
    # Prevent "Fatal error on SSL transport" / "Event loop is closed" on Windows with asyncpg SSL
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# Ensure both project root and backend dir are in python path
current_dir = Path(__file__).resolve().parent
project_root = current_dir.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))
if str(current_dir.parent) not in sys.path:
    sys.path.insert(0, str(current_dir.parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

try:
    import structlog
    logger = structlog.get_logger(__name__)
except ImportError:
    import logging
    logger = logging.getLogger(__name__)

from backend.app.core.config import settings
from backend.app.core.database import engine, Base
from backend.app.api.v1.router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: ensure tables exist in Neon DB
    logger.info("startup_initializing_database_tables")
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        logger.info("database_tables_initialized_successfully")

        # Ensure default creator user exists for relational integrity
        try:
            from sqlalchemy.future import select
            from backend.app.core.database import AsyncSessionLocal
            from backend.app.models.user import User

            async with AsyncSessionLocal() as session:
                res = await session.execute(select(User).where(User.id == "creator_001"))
                existing_user = res.scalar_one_or_none()
                if not existing_user:
                    default_user = User(
                        id="creator_001",
                        clerk_id="clerk_creator_001",
                        email="creator@shortify.ai",
                        full_name="Creator User"
                    )
                    session.add(default_user)
                    await session.commit()
                    logger.info("default_creator_user_seeded")
        except Exception as seed_err:
            logger.warn("user_seed_check_failed", error=str(seed_err))

    except Exception as e:
        logger.error("database_table_init_failed", error=str(e))
    yield
    # Shutdown
    logger.info("shutdown_closing_engine_connections")
    try:
        await engine.dispose()
    except Exception:
        pass

app = FastAPI(
    title="Shortify AI API",
    description="Autonomous Long-to-Shorts Video Repurposing Platform with Multimodal Viral Detection, Smart 9:16 Reframing, and Animated Subtitles",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount local media directory for serving previews and rendered exports
os.makedirs(settings.LOCAL_STORAGE_DIR, exist_ok=True)
app.mount("/storage", StaticFiles(directory=settings.LOCAL_STORAGE_DIR), name="storage")

# Include API v1 routes
app.include_router(api_router, prefix="/api/v1")

@app.get("/health", tags=["Health"])
async def health_check():
    """System health check and status verification."""
    return {
        "status": "online",
        "service": "Shortify AI Backend",
        "version": "1.0.0",
        "environment": settings.APP_ENV,
        "viral_threshold": settings.VIRAL_SCORE_THRESHOLD
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
