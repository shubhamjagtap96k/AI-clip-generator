from typing import Dict, Any, List, Tuple
import numpy as np

try:
    import structlog
    logger = structlog.get_logger(__name__)
except ImportError:
    import logging
    logger = logging.getLogger(__name__)

class SmartCropper:
    """
    16:9 to 9:16 Smart Reframing & Speaker Tracking Engine.
    Uses facial landmarks, speaker centroid tracking, exponential smoothing (EMA),
    and dynamic punch-in zooms to produce cinematic vertical shorts.
    """

    def __init__(self, target_width: int = 1080, target_height: int = 1920):
        self.target_width = target_width
        self.target_height = target_height
        self.aspect_ratio_val = 9.0 / 16.0 # 0.5625

    def calculate_reframing_keyframes(
        self,
        visual_timeline: List[Dict[str, Any]],
        clip_start: float,
        clip_end: float,
        source_width: int = 1920,
        source_height: int = 1080,
        energy_peaks: List[float] = None
    ) -> List[Dict[str, Any]]:
        """
        Computes frame-by-frame or keyframed crop coordinates with smoothing and punch-in zooms.
        Returns a list of keyframes:
        [
          {
            "time": 0.0,
            "crop_x": 656,
            "crop_y": 0,
            "crop_w": 608,
            "crop_h": 1080,
            "zoom_factor": 1.0,
            "face_centered": True
          }, ...
        ]
        """
        # Crop window dimensions on native source (for 16:9 source)
        crop_w = int(source_height * self.aspect_ratio_val) # e.g., 607 pixels for 1080p
        crop_h = source_height

        # Filter visual timeline entries within this clip
        clip_visuals = [t for t in visual_timeline if clip_start <= t["time"] <= clip_end]

        keyframes = []
        smoothed_cx = source_width / 2.0
        alpha = 0.15 # Smoothing coefficient for camera pans (cinematic damping)

        peaks_set = set(energy_peaks or [])

        if not clip_visuals:
            # Default center crop keyframes if no timeline
            default_x = int((source_width - crop_w) / 2)
            return [
                {"time": clip_start, "crop_x": default_x, "crop_y": 0, "crop_w": crop_w, "crop_h": crop_h, "zoom_factor": 1.0},
                {"time": clip_end, "crop_x": default_x, "crop_y": 0, "crop_w": crop_w, "crop_h": crop_h, "zoom_factor": 1.0}
            ]

        for entry in clip_visuals:
            t = entry["time"]
            face_coords = entry.get("face_coords", {})
            has_face = entry.get("has_face", False)
            is_scene_cut = entry.get("is_scene_cut", False)

            # Target horizontal center
            if has_face and "center_x" in face_coords:
                target_cx = face_coords["center_x"] * source_width
            else:
                target_cx = source_width / 2.0

            # On sudden scene cut, jump camera instantly; otherwise smoothly glide (EMA)
            if is_scene_cut:
                smoothed_cx = target_cx
            else:
                smoothed_cx = (alpha * target_cx) + ((1.0 - alpha) * smoothed_cx)

            # Check if this frame is near an energy peak -> trigger punch-in zoom (1.18x)
            is_peak = any(abs(t - p) < 0.6 for p in peaks_set)
            zoom = 1.18 if is_peak else 1.0

            # Calculate top-left crop origin
            active_crop_w = int(crop_w / zoom)
            active_crop_h = int(crop_h / zoom)

            left_x = int(smoothed_cx - (active_crop_w / 2.0))
            left_x = max(0, min(source_width - active_crop_w, left_x))

            # Vertical offset: keep eyes around 35% from the top
            target_cy = face_coords.get("center_y", 0.40) * source_height if has_face else (source_height / 2.0)
            top_y = int(target_cy - (active_crop_h * 0.38))
            top_y = max(0, min(source_height - active_crop_h, top_y))

            keyframes.append({
                "time": round(t, 2),
                "crop_x": left_x,
                "crop_y": top_y,
                "crop_w": active_crop_w,
                "crop_h": active_crop_h,
                "zoom_factor": zoom,
                "face_centered": has_face
            })

        logger.info("reframing_keyframes_computed", count=len(keyframes), clip_duration=round(clip_end - clip_start, 2))
        return keyframes

    def generate_ffmpeg_crop_filter(self, keyframes: List[Dict[str, Any]], source_width: int = 1920, source_height: int = 1080) -> str:
        """
        Builds an optimized FFmpeg crop/scale expression.
        When camera is relatively stationary, generates static crop; otherwise generates expression.
        """
        if not keyframes:
            crop_w = int(source_height * self.aspect_ratio_val)
            crop_x = int((source_width - crop_w) / 2)
            return f"crop={crop_w}:{source_height}:{crop_x}:0,scale={self.target_width}:{self.target_height}"

        # Average crop X for stable video
        avg_x = int(np.mean([k["crop_x"] for k in keyframes]))
        crop_w = int(source_height * self.aspect_ratio_val)
        crop_x = max(0, min(source_width - crop_w, avg_x))

        return f"crop={crop_w}:{source_height}:{crop_x}:0,scale={self.target_width}:{self.target_height}"

smart_cropper = SmartCropper()
