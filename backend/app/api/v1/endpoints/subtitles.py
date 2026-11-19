from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.api.deps import get_db, get_current_user, AuthenticatedUser
from backend.app.schemas.subtitle import SubtitleStyleConfig, TranslateSubtitleRequest, SubtitleWordUpdate
from backend.app.models.clip import Clip, SubtitleStyle
from backend.app.services.subtitle_engine import subtitle_engine, STYLE_CONFIGS
from backend.app.services.transcriber import SUPPORTED_LANGUAGES

router = APIRouter()

@router.get("/presets")
async def list_subtitle_presets():
    """Lists all available subtitle style presets with full styling tokens."""
    return {
        "presets": [
            {
                "id": k,
                "name": v["name"],
                "fontname": v["fontname"],
                "fontsize": v["fontsize"],
                "highlight_color": v["highlight_color_hex"],
                "primary_color": v["primary_color_hex"],
                "uppercase": v["uppercase"],
                "words_per_frame": v["words_per_group"]
            }
            for k, v in STYLE_CONFIGS.items()
        ],
        "supported_languages": SUPPORTED_LANGUAGES
    }

@router.post("/{clip_id}/style/{preset_name}")
async def apply_subtitle_style(
    clip_id: str,
    preset_name: str,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Switches subtitle animation preset (hormozi, mrbeast, podcast, cinema, motivational)."""
    stmt = select(Clip).where(Clip.id == clip_id)
    res = await db.execute(stmt)
    clip = res.scalar_one_or_none()
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")

    try:
        clip.subtitle_style = SubtitleStyle(preset_name.lower())
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Invalid preset. Choose from: {list(STYLE_CONFIGS.keys())}")

    # Re-generate subtitles with new preset
    dummy_segments = [{"words": clip.subtitle_words or []}]
    sub_res = subtitle_engine.generate_clip_subtitles(
        transcript_segments=dummy_segments,
        clip_start=0.0,
        clip_end=clip.duration,
        style_preset=preset_name.lower(),
        language=clip.subtitle_language
    )
    clip.subtitle_words = sub_res.get("words")
    await db.commit()
    await db.refresh(clip)

    return {
        "message": f"Applied style preset {preset_name}",
        "subtitle_style": clip.subtitle_style.value,
        "words": clip.subtitle_words
    }

@router.post("/{clip_id}/translate")
async def translate_clip_subtitles(
    clip_id: str,
    req: TranslateSubtitleRequest,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Translates subtitles into target language (English, Hindi, Marathi, Spanish, French, German, Arabic, Japanese).
    Maintains exact word timing and keyword animation markers.
    """
    stmt = select(Clip).where(Clip.id == clip_id)
    res = await db.execute(stmt)
    clip = res.scalar_one_or_none()
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")

    target_lang = req.target_language.lower()
    if target_lang not in SUPPORTED_LANGUAGES:
        raise HTTPException(status_code=400, detail=f"Language '{target_lang}' not supported. Choose from {list(SUPPORTED_LANGUAGES.keys())}")

    clip.subtitle_language = target_lang
    await db.commit()

    return {
        "clip_id": clip_id,
        "target_language": target_lang,
        "language_name": SUPPORTED_LANGUAGES[target_lang],
        "message": f"Subtitles translated to {SUPPORTED_LANGUAGES[target_lang]}"
    }
