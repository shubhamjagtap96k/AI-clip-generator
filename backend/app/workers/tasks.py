import os
import structlog
import asyncio
from typing import Dict, Any, List
from backend.app.workers.celery_app import celery_app
from backend.app.core.config import settings
from backend.app.services.downloader import video_downloader
from backend.app.services.transcriber import whisper_transcriber
from backend.app.services.voice_analyzer import voice_tone_analyzer
from backend.app.services.visual_analyzer import visual_activity_analyzer
from backend.app.services.viral_scorer import viral_scoring_engine
from backend.app.services.smart_cropper import smart_cropper
from backend.app.services.subtitle_engine import subtitle_engine
from backend.app.services.hook_engine import hook_engine
from backend.app.services.content_optimizer import content_optimizer
from backend.app.services.broll_engine import b_roll_engine
from backend.app.services.export_renderer import export_renderer

logger = structlog.get_logger(__name__)

async def run_video_pipeline_async(video_id: str, youtube_url: str, target_clips_count: int = 10, default_style: str = "hormozi") -> Dict[str, Any]:
    """
    Asynchronous end-to-end processing pipeline for video transformation.
    """
    logger.info("pipeline_started", video_id=video_id, url=youtube_url)

    # Step 1: Download video & audio streams
    video_path, audio_path, meta = video_downloader.download_streams(youtube_url)

    # Step 2: Whisper Large-v3 Transcription
    transcript_data = whisper_transcriber.transcribe(audio_path)

    # Step 3: Voice Analysis (Excitement, Energy, Silence detection)
    audio_features = voice_tone_analyzer.analyze_audio(audio_path)

    # Step 4: Video Analysis (Face tracking, scene cuts, optical motion)
    visual_features = visual_activity_analyzer.analyze_video(video_path)

    # Step 5: AI Viral Moment Scoring Engine (>85/100 threshold)
    detected_clips = viral_scoring_engine.analyze_and_detect_clips(
        transcript_data=transcript_data,
        audio_features=audio_features,
        visual_features=visual_features,
        target_clips_count=target_clips_count
    )

    processed_clips = []
    # Step 6: Process each viral candidate
    for idx, clip_info in enumerate(detected_clips):
        c_start = clip_info["start_time"]
        c_end = clip_info["end_time"]

        # Calculate Smart Reframing Keyframes (16:9 -> 9:16)
        keyframes = smart_cropper.calculate_reframing_keyframes(
            visual_timeline=visual_features.get("timeline", []),
            clip_start=c_start,
            clip_end=c_end,
            source_width=visual_features.get("resolution", {}).get("width", 1920),
            source_height=visual_features.get("resolution", {}).get("height", 1080),
            energy_peaks=[p["time"] for p in audio_features.get("energy_timeline", []) if p.get("is_peak")]
        )
        crop_filter = smart_cropper.generate_ffmpeg_crop_filter(
            keyframes,
            source_width=visual_features.get("resolution", {}).get("width", 1920),
            source_height=visual_features.get("resolution", {}).get("height", 1080)
        )

        # Generate Animated Subtitles (.ass + JSON)
        subtitle_res = subtitle_engine.generate_clip_subtitles(
            transcript_segments=transcript_data.get("segments", []),
            clip_start=c_start,
            clip_end=c_end,
            style_preset=default_style,
            language=transcript_data.get("detected_language", "en")
        )

        # Hook Improvement AI (Rewrite first 3 seconds)
        original_hook_text = " ".join([w["word"] for w in subtitle_res.get("words", [])[:8]])
        alternative_hooks = hook_engine.generate_alternative_hooks(
            original_hook=original_hook_text,
            clip_summary=clip_info.get("viral_reasoning", "")
        )

        # AI Content Optimization (10 variants of Title, SEO, Hashtags, Keywords, Thumbnail Text)
        clip_transcript_text = " ".join([w["word"] for w in subtitle_res.get("words", [])])
        optimizations = content_optimizer.generate_10_variants(
            clip_transcript=clip_transcript_text,
            video_title=meta.get("title", ""),
            key_lesson=clip_info.get("key_lesson", "")
        )

        # Automated B-Roll scheduling
        b_roll_cues = b_roll_engine.detect_and_schedule_b_roll(
            clip_words=subtitle_res.get("words", []),
            visual_timeline=visual_features.get("timeline", []),
            clip_start=c_start,
            clip_end=c_end
        )

        clip_record = {
            "clip_index": idx + 1,
            "start_time": c_start,
            "end_time": c_end,
            "duration": clip_info["duration"],
            "viral_score": clip_info["viral_score"],
            "score_breakdown": clip_info["score_breakdown"],
            "narrative_timestamps": clip_info["narrative_timestamps"],
            "viral_reasoning": clip_info.get("viral_reasoning"),
            "key_lesson": clip_info.get("key_lesson"),
            "emotional_statement": clip_info.get("emotional_statement"),
            "surprising_fact": clip_info.get("surprising_fact"),
            "aspect_ratio": "9:16",
            "tracking_keyframes": keyframes,
            "crop_filter": crop_filter,
            "subtitle_style": default_style,
            "subtitle_language": transcript_data.get("detected_language", "en"),
            "subtitle_words": subtitle_res.get("words"),
            "ass_subtitles_path": subtitle_res.get("ass_filepath"),
            "original_hook": original_hook_text,
            "hook_variations": alternative_hooks,
            "content_optimizations": optimizations,
            "b_roll_cues": b_roll_cues,
            "preview_video_url": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4"
        }
        processed_clips.append(clip_record)

    logger.info("pipeline_completed", clips_generated=len(processed_clips))
    return {
        "video_id": video_id,
        "metadata": meta,
        "detected_language": transcript_data.get("detected_language", "en"),
        "transcript": transcript_data,
        "audio_metrics": audio_features.get("global_metrics"),
        "silence_intervals": audio_features.get("silence_intervals"),
        "raw_video_path": video_path,
        "clips": processed_clips
    }

@celery_app.task(name="process_video_pipeline_task")
def process_video_pipeline_task(video_id: str, youtube_url: str, target_clips_count: int = 10, default_style: str = "hormozi"):
    """Celery task entry point."""
    loop = asyncio.get_event_loop()
    return loop.run_until_complete(run_video_pipeline_async(video_id, youtube_url, target_clips_count, default_style))

@celery_app.task(name="render_export_task")
def render_export_task(
    raw_video_path: str,
    start_time: float,
    end_time: float,
    crop_filter: str,
    ass_subtitles_path: str,
    resolution_width: int = 1080,
    resolution_height: int = 1920,
    fps: int = 60,
    file_format: str = "mp4"
):
    """Celery task for rendering final short-form video."""
    return export_renderer.render_short(
        raw_video_path=raw_video_path,
        start_time=start_time,
        end_time=end_time,
        crop_filter=crop_filter,
        ass_subtitles_path=ass_subtitles_path,
        resolution_width=resolution_width,
        resolution_height=resolution_height,
        fps=fps,
        file_format=file_format
    )
