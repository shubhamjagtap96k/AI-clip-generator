import uuid
import structlog
from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.api.deps import get_db, get_current_user, AuthenticatedUser
from backend.app.schemas.video import VideoCreateRequest, BatchVideoCreateRequest, VideoResponse, VideoDetailResponse
from backend.app.models.video import Video, ProcessingStatus
from backend.app.models.clip import Clip, ClipStatus
from backend.app.workers.tasks import run_video_pipeline_async

router = APIRouter()
logger = structlog.get_logger(__name__)

async def process_video_background_wrapper(video_id: str, url: str, target_count: int, style: str):
    """Background task runner when Celery is not active."""
    try:
        from backend.app.core.database import AsyncSessionLocal
        result = await run_video_pipeline_async(video_id, url, target_count, style)

        async with AsyncSessionLocal() as session:
            q = await session.execute(select(Video).where(Video.id == video_id))
            video = q.scalar_one_or_none()
            if video:
                meta = result.get("metadata", {})
                video.title = meta.get("title", video.title)
                video.description = meta.get("description", "")
                video.channel_name = meta.get("channel", "")
                video.thumbnail_url = meta.get("thumbnail")
                video.duration_seconds = meta.get("duration", 0.0)
                video.detected_language = result.get("detected_language", "en")
                video.transcript_json = result.get("transcript")
                video.audio_features_json = result.get("audio_metrics")
                video.raw_video_path = result.get("raw_video_path")
                video.status = ProcessingStatus.COMPLETED
                video.progress_percentage = 100

                # Save generated clips
                for c in result.get("clips", []):
                    db_clip = Clip(
                        id=str(uuid.uuid4()),
                        video_id=video.id,
                        start_time=c["start_time"],
                        end_time=c["end_time"],
                        duration=c["duration"],
                        viral_score=c["viral_score"],
                        score_breakdown=c["score_breakdown"],
                        hook_start=c["narrative_timestamps"]["hook"]["start"],
                        hook_end=c["narrative_timestamps"]["hook"]["end"],
                        main_value_start=c["narrative_timestamps"]["main_value"]["start"],
                        main_value_end=c["narrative_timestamps"]["main_value"]["end"],
                        cta_start=c["narrative_timestamps"]["cta"]["start"],
                        cta_end=c["narrative_timestamps"]["cta"]["end"],
                        viral_reasoning=c.get("viral_reasoning"),
                        key_lesson=c.get("key_lesson"),
                        emotional_statement=c.get("emotional_statement"),
                        surprising_fact=c.get("surprising_fact"),
                        aspect_ratio="9:16",
                        tracking_keyframes=c.get("tracking_keyframes"),
                        subtitle_style=c["subtitle_style"],
                        subtitle_language=c["subtitle_language"],
                        subtitle_words=c.get("subtitle_words"),
                        original_hook=c.get("original_hook"),
                        hook_variations=c.get("hook_variations"),
                        content_optimizations=c.get("content_optimizations"),
                        b_roll_cues=c.get("b_roll_cues"),
                        status=ClipStatus.DETECTED,
                        preview_video_url=c.get("preview_video_url")
                    )
                    session.add(db_clip)

                await session.commit()
    except Exception as e:
        logger.error("background_pipeline_error", video_id=video_id, error=str(e))
        from backend.app.core.database import AsyncSessionLocal
        async with AsyncSessionLocal() as session:
            q = await session.execute(select(Video).where(Video.id == video_id))
            video = q.scalar_one_or_none()
            if video:
                video.status = ProcessingStatus.FAILED
                video.error_message = str(e)
                await session.commit()

@router.post("/", response_model=VideoResponse, status_code=status.HTTP_201_CREATED)
async def submit_video(
    req: VideoCreateRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Submits a YouTube video URL for full AI pipeline processing.
    Extracts audio, transcribes with Whisper, scores viral moments, reframes to 9:16,
    and generates animated subtitles.
    """
    video_id = str(uuid.uuid4())
    video = Video(
        id=video_id,
        user_id=user.user_id,
        source_url=req.url,
        title="Processing YouTube Video...",
        status=ProcessingStatus.DOWNLOADING,
        progress_percentage=10
    )
    db.add(video)
    await db.commit()
    await db.refresh(video)

    # Launch processing pipeline asynchronously
    background_tasks.add_task(
        process_video_background_wrapper,
        video_id,
        req.url,
        req.target_clips_count,
        req.subtitle_style
    )

    return VideoResponse(
        id=video.id,
        title=video.title,
        channel_name=video.channel_name,
        thumbnail_url=video.thumbnail_url,
        duration_seconds=video.duration_seconds,
        detected_language=video.detected_language,
        status=video.status.value,
        progress_percentage=video.progress_percentage,
        error_message=video.error_message,
        created_at=video.created_at,
        clips_count=0
    )

@router.post("/batch", response_model=List[VideoResponse])
async def submit_batch_videos(
    req: BatchVideoCreateRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Submits multiple YouTube URLs for bulk processing across workers."""
    created_videos = []
    for url in req.urls:
        video_id = str(uuid.uuid4())
        video = Video(
            id=video_id,
            user_id=user.user_id,
            source_url=url,
            title="Processing Batch Video...",
            status=ProcessingStatus.DOWNLOADING,
            progress_percentage=5
        )
        db.add(video)
        created_videos.append(video)

    await db.commit()

    for v, url in zip(created_videos, req.urls):
        await db.refresh(v)
        background_tasks.add_task(
            process_video_background_wrapper,
            v.id,
            url,
            req.target_clips_count,
            req.subtitle_style
        )

    return [
        VideoResponse(
            id=v.id,
            title=v.title,
            channel_name=v.channel_name,
            thumbnail_url=v.thumbnail_url,
            duration_seconds=v.duration_seconds,
            detected_language=v.detected_language,
            status=v.status.value,
            progress_percentage=v.progress_percentage,
            error_message=v.error_message,
            created_at=v.created_at,
            clips_count=0
        ) for v in created_videos
    ]

@router.get("/", response_model=List[VideoResponse])
async def list_videos(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Lists all processed and pending videos for the current user/workspace."""
    stmt = select(Video).order_by(Video.created_at.desc()).offset(skip).limit(limit)
    res = await db.execute(stmt)
    videos = res.scalars().all()

    output = []
    for v in videos:
        # Count clips
        clips_res = await db.execute(select(Clip).where(Clip.video_id == v.id))
        count = len(clips_res.scalars().all())
        output.append(VideoResponse(
            id=v.id,
            title=v.title,
            channel_name=v.channel_name,
            thumbnail_url=v.thumbnail_url,
            duration_seconds=v.duration_seconds,
            detected_language=v.detected_language,
            status=v.status.value,
            progress_percentage=v.progress_percentage,
            error_message=v.error_message,
            created_at=v.created_at,
            clips_count=count
        ))
    return output

@router.get("/{video_id}", response_model=VideoDetailResponse)
async def get_video_detail(
    video_id: str,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Retrieves full details of a specific video including full transcript and timeline features."""
    stmt = select(Video).where(Video.id == video_id)
    res = await db.execute(stmt)
    v = res.scalar_one_or_none()
    if not v:
        raise HTTPException(status_code=404, detail="Video not found")

    clips_res = await db.execute(select(Clip).where(Clip.video_id == v.id))
    count = len(clips_res.scalars().all())

    return VideoDetailResponse(
        id=v.id,
        source_url=v.source_url,
        title=v.title,
        channel_name=v.channel_name,
        thumbnail_url=v.thumbnail_url,
        duration_seconds=v.duration_seconds,
        detected_language=v.detected_language,
        status=v.status.value,
        progress_percentage=v.progress_percentage,
        error_message=v.error_message,
        created_at=v.created_at,
        clips_count=count,
        transcript=v.transcript_json.get("segments") if v.transcript_json else None,
        sponsor_segments=v.sponsor_segments_json,
        audio_metrics=v.audio_features_json
    )
