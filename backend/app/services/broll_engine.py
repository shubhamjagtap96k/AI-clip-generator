from typing import Dict, Any, List
from backend.app.core.config import settings

try:
    import structlog
    logger = structlog.get_logger(__name__)
except ImportError:
    import logging
    logger = logging.getLogger(__name__)

B_ROLL_STOCK_PRESETS = {
    "artificial intelligence": {
        "asset_type": "motion_graphic",
        "title": "Neural Network Glowing Mesh",
        "url": "https://assets.shortify.ai/broll/ai_neural_grid.mp4",
        "tags": ["ai", "machine learning", "neural", "future"]
    },
    "money": {
        "asset_type": "motion_graphic",
        "title": "Floating Currency & Stock Chart",
        "url": "https://assets.shortify.ai/broll/crypto_green_chart.mp4",
        "tags": ["money", "cash", "crypto", "growth"]
    },
    "business": {
        "asset_type": "footage",
        "title": "High Rise Office Time-lapse",
        "url": "https://assets.shortify.ai/broll/city_skyline_timelapse.mp4",
        "tags": ["business", "company", "office", "work"]
    },
    "fail": {
        "asset_type": "icon_overlay",
        "title": "Red Warning Glitch Effect",
        "url": "https://assets.shortify.ai/broll/glitch_warning_overlay.mp4",
        "tags": ["fail", "mistake", "danger", "stop"]
    },
    "default": {
        "asset_type": "motion_background",
        "title": "Dark Ambient Kinetic Gradient",
        "url": "https://assets.shortify.ai/broll/dark_ambient_gradient.mp4",
        "tags": ["ambient", "dark", "gradient"]
    }
}

class BRollEngine:
    """
    Automated B-Roll Insertion Engine.
    Detects moments where talking head footage remains visually static (> 3.0s with low motion),
    extracts contextual concepts from the transcript, and schedules B-roll cutaways and motion graphics.
    """

    def detect_and_schedule_b_roll(
        self,
        clip_words: List[Dict[str, Any]],
        visual_timeline: List[Dict[str, Any]],
        clip_start: float,
        clip_end: float
    ) -> List[Dict[str, Any]]:
        """
        Scans visual timeline for static motion (> 3s without scene cut or gesture).
        Identifies spoken words during that interval and maps to B-roll stock cues.
        """
        cues = []
        clip_duration = clip_end - clip_start

        # Scan for static windows (motion energy < 20 for >= 3 seconds)
        static_start = None
        static_threshold_duration = 3.0

        for vt in visual_timeline:
            if not (clip_start <= vt["time"] <= clip_end):
                continue

            rel_time = round(vt["time"] - clip_start, 2)
            motion = vt.get("motion_energy", 30.0)

            if motion < 25.0:
                if static_start is None:
                    static_start = rel_time
            else:
                if static_start is not None:
                    span = rel_time - static_start
                    if span >= static_threshold_duration:
                        # Find what words were spoken during this window
                        cue = self._match_b_roll_for_interval(clip_words, static_start, rel_time)
                        if cue:
                            cues.append(cue)
                    static_start = None

        # Check tail if clip ended while static
        if static_start is not None and (clip_duration - static_start) >= static_threshold_duration:
            cue = self._match_b_roll_for_interval(clip_words, static_start, clip_duration)
            if cue:
                cues.append(cue)

        # If video is dynamic throughout but over 20s, insert 1 contextual B-roll at midway for pacing
        if not cues and clip_duration >= 20.0:
            mid_start = round(clip_duration * 0.4, 2)
            mid_end = round(mid_start + 3.0, 2)
            cues.append(self._match_b_roll_for_interval(clip_words, mid_start, mid_end))

        logger.info("b_roll_cues_generated", count=len(cues))
        return cues

    def _match_b_roll_for_interval(self, words: List[Dict[str, Any]], start: float, end: float) -> Dict[str, Any]:
        """Finds spoken keyword within [start, end] and selects best B-roll asset."""
        interval_words = [w["raw_word"].lower() for w in words if start <= w["start"] <= end]
        combined_text = " ".join(interval_words)

        matched_key = "default"
        for key in B_ROLL_STOCK_PRESETS:
            if key in combined_text:
                matched_key = key
                break

        preset = B_ROLL_STOCK_PRESETS[matched_key]
        return {
            "keyword": matched_key.title(),
            "start_time": round(start, 2),
            "end_time": round(end, 2),
            "duration": round(end - start, 2),
            "asset_type": preset["asset_type"],
            "asset_title": preset["title"],
            "asset_url": preset["url"]
        }

b_roll_engine = BRollEngine()
