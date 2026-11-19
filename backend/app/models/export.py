from sqlalchemy import Column, String, Integer, Float, ForeignKey, Enum as SQLEnum, JSON
from sqlalchemy.orm import relationship
import enum
from backend.app.core.database import Base
from backend.app.models.base import TimestampMixin, UUIDPrimaryKeyMixin

class ExportFormat(str, enum.Enum):
    MP4 = "mp4"
    MOV = "mov"

class ExportStatus(str, enum.Enum):
    QUEUED = "queued"
    RENDERING = "rendering"
    COMPLETED = "completed"
    FAILED = "failed"

class ExportJob(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "export_jobs"

    clip_id = Column(String(36), ForeignKey("clips.id"), nullable=False)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), default="creator_001", nullable=True)

    resolution_width = Column(Integer, default=1080, nullable=False)
    resolution_height = Column(Integer, default=1920, nullable=False)
    fps = Column(Integer, default=60, nullable=False) # 30 or 60 fps
    file_format = Column(SQLEnum(ExportFormat), default=ExportFormat.MP4, nullable=False)

    status = Column(SQLEnum(ExportStatus), default=ExportStatus.QUEUED, nullable=False)
    progress_percentage = Column(Integer, default=0, nullable=False)

    output_s3_url = Column(String(1024), nullable=True)
    file_size_bytes = Column(Integer, default=0, nullable=False)
    render_duration_seconds = Column(Float, default=0.0, nullable=False)
    error_log = Column(String(2048), nullable=True)

    clip = relationship("Clip", back_populates="export_jobs")
