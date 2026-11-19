from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime

class ViralScoreBreakdown(BaseModel):
    retention_prediction: float = Field(..., description="Audience retention probability (30% weight)")
    curiosity_gap: float = Field(..., description="Curiosity gap score (15% weight)")
    emotional_intensity: float = Field(..., description="Emotional intensity score (15% weight)")
    surprise_factor: float = Field(..., description="Surprise factor score (10% weight)")
    visual_activity: float = Field(..., description="Visual activity & movement score (10% weight)")
    storytelling: float = Field(..., description="Storytelling score (10% weight)")
    educational_value: float = Field(..., description="Educational value score (10% weight)")
    controversy: Optional[float] = 0.0
    humor_score: Optional[float] = 0.0
    speech_energy: Optional[float] = 0.0

class NarrativeTimestamps(BaseModel):
    hook: Dict[str, float] = Field(..., description="{'start': float, 'end': float}")
    main_value: Dict[str, float] = Field(..., description="{'start': float, 'end': float}")
    cta: Dict[str, float] = Field(..., description="{'start': float, 'end': float}")

class HookVariation(BaseModel):
    index: Optional[int] = 0
    text: str
    psychological_angle: Optional[str] = "Curiosity Gap"
    predicted_retention_boost: Optional[str] = "+38% retention in first 3s"
    impact_score: Optional[float] = 92.0
    hook_type: Optional[str] = "curiosity_gap"

class ContentOptimizationVariant(BaseModel):
    shorts_title: str
    seo_description: str
    hashtags: List[str]
    keywords: List[str]
    thumbnail_text: str

class BRollCue(BaseModel):
    keyword: str
    start_time: float
    end_time: float
    asset_type: str # "motion_graphic", "ai_footage", "icon_overlay"
    asset_url: Optional[str] = None

class TrackingKeyframe(BaseModel):
    time: float
    center_x_norm: float # normalized 0.0 - 1.0 (X position of speaker face)
    center_y_norm: float
    zoom_factor: float # 1.0 to 1.35x

class ClipResponse(BaseModel):
    id: str
    video_id: str
    start_time: float
    end_time: float
    duration: float
    viral_score: float
    score_breakdown: ViralScoreBreakdown
    narrative_timestamps: NarrativeTimestamps
    viral_reasoning: Optional[str]
    key_lesson: Optional[str]
    emotional_statement: Optional[str]
    surprising_fact: Optional[str]
    subtitle_style: str
    subtitle_language: str
    subtitle_words: Optional[List[Dict[str, Any]]] = None
    status: str
    preview_video_url: Optional[str]
    final_video_url: Optional[str]
    original_hook: Optional[str]
    hook_variations: Optional[List[HookVariation]]
    content_optimizations: Optional[List[ContentOptimizationVariant]]
    b_roll_cues: Optional[List[BRollCue]]
    created_at: datetime

    class Config:
        from_attributes = True

class ClipUpdateRequest(BaseModel):
    start_time: Optional[float] = None
    end_time: Optional[float] = None
    subtitle_style: Optional[str] = None
    subtitle_language: Optional[str] = None
    selected_hook_index: Optional[int] = None
    b_roll_cues: Optional[List[BRollCue]] = None
