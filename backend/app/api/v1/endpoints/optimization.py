from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.api.deps import get_db, get_current_user, AuthenticatedUser
from backend.app.schemas.clip import ContentOptimizationVariant
from backend.app.models.clip import Clip
from backend.app.models.video import Video
from backend.app.services.content_optimizer import content_optimizer

router = APIRouter()

@router.get("/{clip_id}", response_model=List[ContentOptimizationVariant])
async def get_content_optimization_variants(
    clip_id: str,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Retrieves 10 algorithm-optimized content distribution packs for YouTube Shorts and Reels."""
    stmt = select(Clip).where(Clip.id == clip_id)
    res = await db.execute(stmt)
    clip = res.scalar_one_or_none()
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")

    if clip.content_optimizations:
        return [ContentOptimizationVariant(**var) for var in clip.content_optimizations]

    # Generate if not pre-computed
    video_stmt = select(Video).where(Video.id == clip.video_id)
    v_res = await db.execute(video_stmt)
    video = v_res.scalar_one_or_none()

    transcript_text = " ".join([w.get("word", "") for w in (clip.subtitle_words or [])])
    variants = content_optimizer.generate_10_variants(
        clip_transcript=transcript_text,
        video_title=video.title if video else "Shorts Video",
        key_lesson=clip.key_lesson or ""
    )
    clip.content_optimizations = variants
    await db.commit()

    return [ContentOptimizationVariant(**var) for var in variants]
