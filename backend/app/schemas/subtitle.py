from typing import List, Optional
from pydantic import BaseModel, Field

class SubtitleStyleConfig(BaseModel):
    preset_name: str # "hormozi", "mrbeast", "podcast", "cinema", "motivational"
    font_family: str
    font_size: int
    primary_color: str # hex e.g. #FFFFFF or #FFFF00
    highlight_color: str # hex e.g. #00FF66 or #FF0055
    stroke_color: str # hex e.g. #000000
    stroke_width: int
    uppercase: bool = True
    words_per_frame: int = 2
    animation_type: str = "bounce" # "bounce", "pop", "fade", "wave"
    enable_emojis: bool = True
    enable_sound_vibration: bool = False

class TranslateSubtitleRequest(BaseModel):
    target_language: str = Field(..., description="Target language code: en, hi, mr, es, fr, de, ar, ja")

class SubtitleWordUpdate(BaseModel):
    index: int
    word: str
    start: float
    end: float
    highlight_color: Optional[str] = None
    emoji: Optional[str] = None
