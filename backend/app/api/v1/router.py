from fastapi import APIRouter
from backend.app.api.v1.endpoints import (
    videos,
    clips,
    subtitles,
    hooks,
    optimization,
    exports,
    billing
)

api_router = APIRouter()

api_router.include_router(videos.router, prefix="/videos", tags=["Videos & YouTube Ingestion"])
api_router.include_router(clips.router, prefix="/clips", tags=["Viral Clips & Editor"])
api_router.include_router(subtitles.router, prefix="/subtitles", tags=["AI Subtitle Engine"])
api_router.include_router(hooks.router, prefix="/hooks", tags=["Hook Improvement AI"])
api_router.include_router(optimization.router, prefix="/optimization", tags=["SEO & Content Optimization"])
api_router.include_router(exports.router, prefix="/exports", tags=["Export & Rendering Pipeline"])
api_router.include_router(billing.router, prefix="/billing", tags=["Subscriptions & Monetization"])
