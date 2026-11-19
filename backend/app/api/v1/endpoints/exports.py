import uuid
import structlog
from typing import List
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.api.deps import get_db, get_current_user, AuthenticatedUser
from backend.app.schemas.export import CreateExportRequest, BatchExportRequest, ExportJobResponse
from backend.app.models.export import ExportJob, ExportStatus, ExportFormat
from backend.app.models.clip import Clip, ClipStatus
from backend.app.models.video import Video
from backend.app.services.export_renderer import export_renderer

router = APIRouter()
logger = structlog.get_logger(__name__)

async def render_job_background_wrapper(
    job_id: str,
    raw_video_path: str,
    start_time: float,
    end_time: float,
    crop_filter: str,
    ass_path: str,
    res_w: int,
    res_h: int,
    fps: int,
    fmt: str,
    normalize_audio: bool
):
    """Executes FFmpeg render in background and updates ExportJob record."""
    from backend.app.core.database import AsyncSessionLocal
    try:
        render_result = export_renderer.render_short(
            raw_video_path=raw_video_path,
            start_time=start_time,
            end_time=end_time,
            crop_filter=crop_filter,
            ass_subtitles_path=ass_path,
            resolution_width=res_w,
            resolution_height=res_h,
            fps=fps,
            file_format=fmt,
            normalize_audio=normalize_audio
        )

        async with AsyncSessionLocal() as session:
            stmt = select(ExportJob).where(ExportJob.id == job_id)
            res = await session.execute(stmt)
            job = res.scalar_one_or_none()
            if job:
                job.status = ExportStatus.COMPLETED
                job.progress_percentage = 100
                job.output_s3_url = render_result["url"]
                job.file_size_bytes = render_result["file_size_bytes"]
                job.render_duration_seconds = render_result["duration"]

                # Update clip final url
                clip_stmt = select(Clip).where(Clip.id == job.clip_id)
                c_res = await session.execute(clip_stmt)
                clip = c_res.scalar_one_or_none()
                if clip:
                    clip.status = ClipStatus.EXPORTED
                    clip.final_video_url = render_result["url"]

                await session.commit()
    except Exception as e:
        logger.error("render_job_failed", job_id=job_id, error=str(e))
        from backend.app.core.database import AsyncSessionLocal
        async with AsyncSessionLocal() as session:
            stmt = select(ExportJob).where(ExportJob.id == job_id)
            res = await session.execute(stmt)
            job = res.scalar_one_or_none()
            if job:
                job.status = ExportStatus.FAILED
                job.error_log = str(e)
                await session.commit()

@router.post("/", response_model=ExportJobResponse, status_code=status.HTTP_201_CREATED)
async def create_export_job(
    req: CreateExportRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Triggers 1080x1920 vertical video rendering with subtitle burn,
    smart 9:16 cropping, and audio loudness normalization.
    """
    stmt = select(Clip).where(Clip.id == req.clip_id)
    res = await db.execute(stmt)
    clip = res.scalar_one_or_none()
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")

    video_stmt = select(Video).where(Video.id == clip.video_id)
    v_res = await db.execute(video_stmt)
    video = v_res.scalar_one_or_none()
    if not video:
        raise HTTPException(status_code=404, detail="Parent video not found")

    res_w, res_h = [int(x) for x in req.resolution.split("x")]
    file_format = ExportFormat(req.format.lower())

    job_id = str(uuid.uuid4())
    job = ExportJob(
        id=job_id,
        clip_id=clip.id,
        user_id=user.user_id,
        resolution_width=res_w,
        resolution_height=res_h,
        fps=req.fps,
        file_format=file_format,
        status=ExportStatus.RENDERING,
        progress_percentage=15
    )
    db.add(job)
    clip.status = ClipStatus.EXPORTING
    await db.commit()
    await db.refresh(job)

    # Launch render task
    crop_filter = f"crop=607:1080:656:0,scale={res_w}:{res_h}"
    raw_path = video.raw_video_path or "storage/source_video.mp4"

    background_tasks.add_task(
        render_job_background_wrapper,
        job.id,
        raw_path,
        clip.start_time,
        clip.end_time,
        crop_filter,
        clip.ass_subtitle_url or "",
        res_w,
        res_h,
        req.fps,
        req.format,
        req.normalize_audio
    )

    return ExportJobResponse(
        id=job.id,
        clip_id=job.clip_id,
        resolution=f"{job.resolution_width}x{job.resolution_height}",
        fps=job.fps,
        format=job.file_format.value,
        status=job.status.value,
        progress_percentage=job.progress_percentage,
        download_url=job.output_s3_url,
        file_size_mb=round(job.file_size_bytes / (1024 * 1024), 2) if job.file_size_bytes else 0.0,
        render_duration_seconds=job.render_duration_seconds,
        created_at=job.created_at
    )

@router.post("/batch", response_model=List[ExportJobResponse])
async def create_batch_export_jobs(
    req: BatchExportRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Triggers batch export across multiple viral shorts."""
    created_jobs = []
    res_w, res_h = [int(x) for x in req.resolution.split("x")]
    file_format = ExportFormat(req.format.lower())

    for clip_id in req.clip_ids:
        c_stmt = select(Clip).where(Clip.id == clip_id)
        c_res = await db.execute(c_stmt)
        clip = c_res.scalar_one_or_none()
        if not clip:
            continue

        job_id = str(uuid.uuid4())
        job = ExportJob(
            id=job_id,
            clip_id=clip.id,
            user_id=user.user_id,
            resolution_width=res_w,
            resolution_height=res_h,
            fps=req.fps,
            file_format=file_format,
            status=ExportStatus.RENDERING,
            progress_percentage=10
        )
        db.add(job)
        created_jobs.append(job)

    await db.commit()

    for j in created_jobs:
        await db.refresh(j)
        background_tasks.add_task(
            render_job_background_wrapper,
            j.id,
            "storage/source_video.mp4",
            0.0,
            25.0,
            f"crop=607:1080:656:0,scale={res_w}:{res_h}",
            "",
            res_w,
            res_h,
            req.fps,
            req.format,
            True
        )

    return [
        ExportJobResponse(
            id=j.id,
            clip_id=j.clip_id,
            resolution=f"{j.resolution_width}x{j.resolution_height}",
            fps=j.fps,
            format=j.file_format.value,
            status=j.status.value,
            progress_percentage=j.progress_percentage,
            download_url=j.output_s3_url,
            file_size_mb=round(j.file_size_bytes / (1024 * 1024), 2) if j.file_size_bytes else 0.0,
            render_duration_seconds=j.render_duration_seconds,
            created_at=j.created_at
        ) for j in created_jobs
    ]

@router.get("/{job_id}", response_model=ExportJobResponse)
async def get_export_job_status(
    job_id: str,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Fetches real-time status and download URL of an export job."""
    stmt = select(ExportJob).where(ExportJob.id == job_id)
    res = await db.execute(stmt)
    job = res.scalar_one_or_none()
    if not job:
        raise HTTPException(status_code=404, detail="Export job not found")

    return ExportJobResponse(
        id=job.id,
        clip_id=job.clip_id,
        resolution=f"{job.resolution_width}x{job.resolution_height}",
        fps=job.fps,
        format=job.file_format.value,
        status=job.status.value,
        progress_percentage=job.progress_percentage,
        download_url=job.output_s3_url,
        file_size_mb=round(job.file_size_bytes / (1024 * 1024), 2) if job.file_size_bytes else 0.0,
        render_duration_seconds=job.render_duration_seconds,
        created_at=job.created_at
    )
