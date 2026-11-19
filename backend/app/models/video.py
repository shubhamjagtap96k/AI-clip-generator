from sqlalchemy import Column, String, Integer, Float, Text, ForeignKey, Enum as SQLEnum, JSON
from sqlalchemy.orm import relationship
import enum
from backend.app.core.database import Base
from backend.app.models.base import TimestampMixin, UUIDPrimaryKeyMixin

class ProcessingStatus(str, enum.Enum):
    PENDING = "pending"
    DOWNLOADING = "downloading"
    TRANSCRIBING = "transcribing"
    ANALYZING = "analyzing"
    GENERATING_CLIPS = "generating_clips"
    COMPLETED = "completed"
    FAILED = "failed"

class Video(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "videos"

    user_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), default="creator_001", nullable=True)
    team_id = Column(String(36), ForeignKey("teams.id"), nullable=True)

    # YouTube & Source Details
    source_url = Column(String(1024), nullable=False)
    youtube_id = Column(String(64), index=True, nullable=True)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    channel_name = Column(String(255), nullable=True)
    thumbnail_url = Column(String(1024), nullable=True)
    duration_seconds = Column(Float, default=0.0, nullable=False)

    # Stored Media Paths
    raw_video_path = Column(String(1024), nullable=True)
    audio_path = Column(String(1024), nullable=True)
    storage_key = Column(String(512), nullable=True)

    # Transcription & Multimodal Analytics
    detected_language = Column(String(32), default="en", nullable=False)
    transcript_json = Column(JSON, nullable=True) # Full word-level timestamp transcript
    audio_features_json = Column(JSON, nullable=True) # Excitement, pitch, energy, silence intervals
    visual_features_json = Column(JSON, nullable=True) # Face presence, scene cuts, motion scores
    sponsor_segments_json = Column(JSON, nullable=True) # Skipped sections (sponsorships / dead-air)

    # Processing State
    status = Column(SQLEnum(ProcessingStatus), default=ProcessingStatus.PENDING, index=True, nullable=False)
    progress_percentage = Column(Integer, default=0, nullable=False)
    error_message = Column(Text, nullable=True)

    # Relationships
    user = relationship("User", back_populates="videos")
    team = relationship("Team", back_populates="videos")
    clips = relationship("Clip", back_populates="video", cascade="all, delete-orphan", order_by="desc(Clip.viral_score)")
