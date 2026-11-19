from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, HttpUrl
from datetime import datetime

class VideoCreateRequest(BaseModel):
    url: str = Field(..., description="YouTube video URL or direct video link")
    target_clips_count: int = Field(default=10, ge=1, le=25, description="Number of viral shorts to generate")
    subtitle_style: str = Field(default="hormozi", description="Default subtitle style preset")
    language: Optional[str] = Field(default="auto", description="Spoken language or auto-detect")
    skip_sponsors: bool = Field(default=True, description="Automatically detect and trim sponsor plugs")
    remove_silence: bool = Field(default=True, description="Remove dead air pauses greater than 0.7s")

class BatchVideoCreateRequest(BaseModel):
    urls: List[str] = Field(..., min_items=1, max_items=10, description="List of YouTube video URLs for bulk generation")
    target_clips_count: int = Field(default=10, ge=1, le=25)
    subtitle_style: str = Field(default="hormozi")

class WordTimestamp(BaseModel):
    word: str
    start: float
    end: float
    confidence: float
    energy: Optional[float] = 0.5
    is_keyword: Optional[bool] = False

class TranscriptSegment(BaseModel):
    text: str
    start: float
    end: float
    words: List[WordTimestamp]

class VideoResponse(BaseModel):
    id: str
    title: str
    channel_name: Optional[str]
    thumbnail_url: Optional[str]
    duration_seconds: float
    detected_language: str
    status: str
    progress_percentage: int
    error_message: Optional[str]
    created_at: datetime
    clips_count: int = 0

    class Config:
        from_attributes = True

class VideoDetailResponse(VideoResponse):
    source_url: str
    transcript: Optional[List[TranscriptSegment]] = None
    sponsor_segments: Optional[List[Dict[str, float]]] = None
    audio_metrics: Optional[Dict[str, Any]] = None
