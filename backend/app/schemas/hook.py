from typing import List, Optional
from pydantic import BaseModel, Field

class HookRewriteRequest(BaseModel):
    clip_id: str
    target_audience: Optional[str] = "Broad YouTube Shorts / TikTok audience"
    custom_instruction: Optional[str] = None

class HookOption(BaseModel):
    index: int
    text: str
    psychological_angle: str # e.g. "Curiosity Gap", "Contrarian", "Urgency/FOMO", "High Stakes", "Story Opener"
    predicted_retention_boost: str # e.g. "+38% retention in first 3s"

class HookRewriteResponse(BaseModel):
    original_hook: str
    rewrites: List[HookOption]
