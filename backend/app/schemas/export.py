from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime

class CreateExportRequest(BaseModel):
    clip_id: str
    resolution: str = Field(default="1080x1920", pattern="^(1080x1920|720x1280)$")
    fps: int = Field(default=60, description="30 or 60 fps")
    format: str = Field(default="mp4", pattern="^(mp4|mov)$")
    burn_subtitles: bool = True
    include_b_roll: bool = True
    normalize_audio: bool = True

class BatchExportRequest(BaseModel):
    clip_ids: List[str] = Field(..., min_items=1, max_items=25)
    resolution: str = "1080x1920"
    fps: int = 60
    format: str = "mp4"

class ExportJobResponse(BaseModel):
    id: str
    clip_id: str
    resolution: str
    fps: int
    format: str
    status: str
    progress_percentage: int
    download_url: Optional[str]
    file_size_mb: Optional[float]
    render_duration_seconds: Optional[float]
    created_at: datetime

    class Config:
        from_attributes = True
