import os
import re
from typing import Dict, Any, List, Optional
from backend.app.core.config import settings

try:
    import structlog
    logger = structlog.get_logger(__name__)
except ImportError:
    import logging
    logger = logging.getLogger(__name__)

KEYWORD_EMOJI_MAP = {
    "money": "💰", "cash": "💵", "dollar": "💵", "revenue": "📈", "profit": "🤑",
    "rich": "💎", "crypto": "🪙", "bitcoin": "🪙", "secret": "🤫", "fire": "🔥",
    "viral": "🚀", "growth": "📊", "failure": "❌", "mistake": "⚠️", "danger": "⚠️",
    "dead": "💀", "lesson": "💡", "brain": "🧠", "mind": "🤯", "stop": "🛑",
    "win": "🏆", "investor": "🤝", "business": "💼", "ai": "🤖", "robot": "🤖",
    "fast": "⚡", "time": "⏳", "clock": "⏰", "world": "🌍", "truth": "👁️"
}

STYLE_CONFIGS = {
    "hormozi": {
        "name": "Alex Hormozi",
        "fontname": "Montserrat",
        "fontsize": 68,
        "primary_colour": "&H0000FFFF",   # Neon Yellow (&HAABBGGRR in ASS)
        "secondary_colour": "&H0000FF00", # Lime Green
        "outline_colour": "&H00000000",   # Pure Black
        "back_colour": "&H80000000",
        "bold": -1,
        "outline": 5.0,
        "shadow": 0.0,
        "alignment": 2, # Bottom center
        "margin_v": 240,
        "uppercase": True,
        "words_per_group": 2,
        "highlight_color_hex": "#00FF66",
        "primary_color_hex": "#FFFF00"
    },
    "mrbeast": {
        "name": "MrBeast",
        "fontname": "Impact",
        "fontsize": 72,
        "primary_colour": "&H00FFFFFF",   # Pure White
        "secondary_colour": "&H0000FFFF", # Electric Yellow
        "outline_colour": "&H00000000",   # Thick Black Outline
        "back_colour": "&H00000000",
        "bold": -1,
        "outline": 7.0,
        "shadow": 2.0,
        "alignment": 2,
        "margin_v": 260,
        "uppercase": True,
        "words_per_group": 3,
        "highlight_color_hex": "#FF3366",
        "primary_color_hex": "#FFFFFF"
    },
    "podcast": {
        "name": "Podcast Modern",
        "fontname": "Inter",
        "fontsize": 54,
        "primary_colour": "&H00FFFFFF",
        "secondary_colour": "&H00CCCCCC",
        "outline_colour": "&H90000000",
        "back_colour": "&H60000000",
        "bold": 0,
        "outline": 2.5,
        "shadow": 0.0,
        "alignment": 2,
        "margin_v": 200,
        "uppercase": False,
        "words_per_group": 4,
        "highlight_color_hex": "#38BDF8",
        "primary_color_hex": "#FFFFFF"
    },
    "cinema": {
        "name": "Cinema Elegance",
        "fontname": "Georgia",
        "fontsize": 52,
        "primary_colour": "&H00E2E8F0",
        "secondary_colour": "&H0038BDF8",
        "outline_colour": "&H00000000",
        "back_colour": "&H00000000",
        "bold": 0,
        "outline": 3.0,
        "shadow": 1.0,
        "alignment": 2,
        "margin_v": 180,
        "uppercase": False,
        "words_per_group": 3,
        "highlight_color_hex": "#FCD34D",
        "primary_color_hex": "#F8FAFC"
    },
    "motivational": {
        "name": "Motivational Kinetic",
        "fontname": "Oswald",
        "fontsize": 70,
        "primary_colour": "&H0000E5FF",
        "secondary_colour": "&H00FF007F",
        "outline_colour": "&H00000000",
        "back_colour": "&H00000000",
        "bold": -1,
        "outline": 6.0,
        "shadow": 0.0,
        "alignment": 2,
        "margin_v": 250,
        "uppercase": True,
        "words_per_group": 2,
        "highlight_color_hex": "#F43F5E",
        "primary_color_hex": "#FFE600"
    }
}

class SubtitleEngine:
    """
    World-class animated subtitle engine for vertical short-form videos.
    Generates word-by-word highlighted text, bounce effects, and emoji injections
    in Advanced SubStation Alpha (.ass) format and Web-renderable JSON.
    """

    def generate_clip_subtitles(
        self,
        transcript_segments: List[Dict[str, Any]],
        clip_start: float,
        clip_end: float,
        style_preset: str = "hormozi",
        language: str = "en",
        insert_emojis: bool = True
    ) -> Dict[str, Any]:
        """
        Extracts words within [clip_start, clip_end], groups them, marks keywords,
        applies style rules, and returns both structured word items and generated ASS file content.
        """
        cfg = STYLE_CONFIGS.get(style_preset.lower(), STYLE_CONFIGS["hormozi"])

        # Extract all words falling in clip interval
        raw_words = []
        for seg in transcript_segments:
            for w in seg.get("words", []):
                if w["end"] > clip_start and w["start"] < clip_end:
                    # Clip relative timestamp
                    rel_start = max(0.0, round(w["start"] - clip_start, 3))
                    rel_end = max(rel_start + 0.1, round(w["end"] - clip_start, 3))
                    clean_text = w["word"].strip()

                    # Keyword & emoji detection
                    clean_lower = re.sub(r'[^\w\s]', '', clean_text.lower())
                    emoji_icon = KEYWORD_EMOJI_MAP.get(clean_lower) if insert_emojis else None
                    is_keyword = emoji_icon is not None or len(clean_lower) > 6

                    formatted_word = clean_text.upper() if cfg["uppercase"] else clean_text
                    if emoji_icon:
                        formatted_word = f"{formatted_word} {emoji_icon}"

                    raw_words.append({
                        "word": formatted_word,
                        "raw_word": clean_text,
                        "start": rel_start,
                        "end": rel_end,
                        "confidence": w.get("confidence", 0.95),
                        "is_keyword": is_keyword,
                        "emoji": emoji_icon
                    })

        # Group words for presentation (e.g. 2 or 3 words at a time)
        grouped_subtitles = []
        words_per_group = cfg["words_per_group"]

        for i in range(0, len(raw_words), words_per_group):
            group_words = raw_words[i:i + words_per_group]
            if not group_words:
                continue

            g_start = group_words[0]["start"]
            g_end = group_words[-1]["end"]

            grouped_subtitles.append({
                "group_index": len(grouped_subtitles),
                "start": g_start,
                "end": g_end,
                "words": group_words,
                "text": " ".join([w["word"] for w in group_words])
            })

        # Generate ASS format content
        ass_script = self._build_ass_script(grouped_subtitles, cfg)

        # Save ASS file locally
        ass_filename = f"subtitles_{style_preset}_{int(clip_start)}.ass"
        ass_filepath = os.path.join(settings.TEMP_DIR, ass_filename)
        with open(ass_filepath, "w", encoding="utf-8") as f:
            f.write(ass_script)

        return {
            "style_preset": style_preset,
            "style_config": cfg,
            "language": language,
            "words": raw_words,
            "grouped_subtitles": grouped_subtitles,
            "ass_filepath": ass_filepath,
            "ass_content": ass_script
        }

    def _format_ass_time(self, seconds: float) -> str:
        """Formats seconds into ASS timestamp format: H:MM:SS.cs"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        centisecs = int(round((seconds - int(seconds)) * 100))
        if centisecs >= 100:
            centisecs = 99
        return f"{hours}:{minutes:02d}:{secs:02d}.{centisecs:02d}"

    def _build_ass_script(self, grouped_subtitles: List[Dict[str, Any]], cfg: Dict[str, Any]) -> str:
        """Constructs an Advanced SubStation Alpha script with word-by-word karaoke and bounce effects."""
        header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{cfg['fontname']},{cfg['fontsize']},{cfg['primary_colour']},{cfg['secondary_colour']},{cfg['outline_colour']},{cfg['back_colour']},{cfg['bold']},0,0,0,100,100,0,0,1,{cfg['outline']},{cfg['shadow']},{cfg['alignment']},40,40,{cfg['margin_v']},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
        dialogue_lines = []

        for group in grouped_subtitles:
            start_str = self._format_ass_time(group["start"])
            end_str = self._format_ass_time(group["end"])

            # Karaoke word timing tags
            karaoke_text_parts = []
            for w in group["words"]:
                # Centiseconds duration of this word
                duration_cs = max(10, int((w["end"] - w["start"]) * 100))
                word_str = w["word"]

                # If keyword, highlight with accent color and scale bounce
                if w.get("is_keyword"):
                    karaoke_text_parts.append(r"{\c" + cfg["secondary_colour"] + r"\t(0,100,\fscx112\fscy112)\t(100,200,\fscx100\fscy100)}" + word_str + r"{\c" + cfg["primary_colour"] + r"}")
                else:
                    karaoke_text_parts.append(r"{\k" + str(duration_cs) + r"}" + word_str)

            line_text = " ".join(karaoke_text_parts)
            dialogue_lines.append(f"Dialogue: 0,{start_str},{end_str},Default,,0,0,0,,{line_text}")

        return header + "\n".join(dialogue_lines) + "\n"

subtitle_engine = SubtitleEngine()
