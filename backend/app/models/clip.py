from sqlalchemy import Column, String, Integer, Float, Text, ForeignKey, Enum as SQLEnum, JSON, Boolean
from sqlalchemy.orm import relationship
import enum
from backend.app.core.database import Base
from backend.app.models.base import TimestampMixin, UUIDPrimaryKeyMixin

class SubtitleStyle(str, enum.Enum):
    HORMOZI = "hormozi"
    MRBEAST = "mrbeast"
    PODCAST = "podcast"
    CINEMA = "cinema"
    MOTIVATIONAL = "motivational"

class ClipStatus(str, enum.Enum):
    DETECTED = "detected"
    EDITING = "editing"
    EXPORTING = "exporting"
    EXPORTED = "exported"
    FAILED = "failed"

class Clip(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "clips"

    video_id = Column(String(36), ForeignKey("videos.id"), nullable=False)

    # Time Bounds (20 - 30 seconds)
    start_time = Column(Float, nullable=False)
    end_time = Column(Float, nullable=False)
    duration = Column(Float, nullable=False)

    # Viral Engine Scoring
    viral_score = Column(Float, index=True, nullable=False) # Total weighted score (0-100)
    score_breakdown = Column(JSON, nullable=False)
    # Breakdown keys:
    # {
    #   "retention_prediction": 92.0,
    #   "curiosity_gap": 88.0,
    #   "emotional_intensity": 85.0,
    #   "surprise_factor": 87.0,
    #   "visual_activity": 82.0,
    #   "storytelling": 90.0,
    #   "educational_value": 86.0,
    #   "controversy": 75.0,
    #   "humor_score": 60.0,
    #   "speech_energy": 89.0
    # }

    # Narrative Segment Timestamps
    hook_start = Column(Float, nullable=True)
    hook_end = Column(Float, nullable=True)
    main_value_start = Column(Float, nullable=True)
    main_value_end = Column(Float, nullable=True)
    cta_start = Column(Float, nullable=True)
    cta_end = Column(Float, nullable=True)

    # AI Reasoning & Insights
    viral_reasoning = Column(Text, nullable=True)
    key_lesson = Column(Text, nullable=True)
    emotional_statement = Column(Text, nullable=True)
    surprising_fact = Column(Text, nullable=True)

    # Smart Reframing & Crop Parameters (16:9 -> 9:16)
    aspect_ratio = Column(String(16), default="9:16", nullable=False)
    tracking_keyframes = Column(JSON, nullable=True) # Face tracking centroid & dynamic zoom keyframes

    # Subtitle Customization
    subtitle_style = Column(SQLEnum(SubtitleStyle), default=SubtitleStyle.HORMOZI, nullable=False)
    subtitle_language = Column(String(32), default="en", nullable=False)
    subtitle_words = Column(JSON, nullable=True) # Word-by-word timestamps & emoji highlights
    ass_subtitle_url = Column(String(1024), nullable=True)

    # Hook Improvements (Original vs 5 AI Rewrites)
    original_hook = Column(Text, nullable=True)
    hook_variations = Column(JSON, nullable=True) # List of 5 AI hooks with retention impact
    selected_hook_index = Column(Integer, default=0, nullable=False)

    # AI Content Optimization (10 SEO & Social Variants)
    content_optimizations = Column(JSON, nullable=True)
    # {
    #   "variants": [
    #     {
    #       "shorts_title": "...",
    #       "seo_description": "...",
    #       "hashtags": ["#shorts", "#viral"],
    #       "keywords": ["ai", "tech"],
    #       "thumbnail_text": "DON'T MISS THIS"
    #     }, ... x10
    #   ]
    # }

    # Automated B-Roll Overlays
    b_roll_cues = Column(JSON, nullable=True)
    # [
    #   {"keyword": "Artificial Intelligence", "start_time": 4.5, "end_time": 7.2, "asset_type": "motion_graphic", "url": "..."}
    # ]

    # Status & Export Reference
    status = Column(SQLEnum(ClipStatus), default=ClipStatus.DETECTED, nullable=False)
    preview_video_url = Column(String(1024), nullable=True)
    final_video_url = Column(String(1024), nullable=True)

    # Relationships
    video = relationship("Video", back_populates="clips")
    export_jobs = relationship("ExportJob", back_populates="clip", cascade="all, delete-orphan")
