from backend.app.services.viral_scorer import viral_scoring_engine
from backend.app.services.subtitle_engine import subtitle_engine
from backend.app.services.smart_cropper import smart_cropper
from backend.app.services.hook_engine import hook_engine

def test_viral_scoring_formula():
    """
    Verifies exact weighted formula:
    Final Score =
    30% retention prediction +
    15% curiosity gap +
    15% emotional intensity +
    10% surprise factor +
    10% visual activity +
    10% storytelling +
    10% educational value
    """
    retention = 90.0
    curiosity = 80.0
    emotion = 85.0
    surprise = 70.0
    visual = 95.0
    storytelling = 88.0
    educational = 92.0

    expected = (
        (90.0 * 0.30) +
        (80.0 * 0.15) +
        (85.0 * 0.15) +
        (70.0 * 0.10) +
        (95.0 * 0.10) +
        (88.0 * 0.10) +
        (92.0 * 0.10)
    )
    expected = round(expected, 1) # 86.8

    calculated = viral_scoring_engine.compute_weighted_score(
        retention=retention,
        curiosity=curiosity,
        emotion=emotion,
        surprise=surprise,
        visual=visual,
        storytelling=storytelling,
        educational=educational
    )

    assert calculated == expected
    assert calculated >= 85.0, "Score meets viral threshold"

def test_subtitle_engine_generation():
    """Verifies subtitle generation and karaoke timing for Alex Hormozi style."""
    sample_segments = [
        {
            "start": 0.0,
            "end": 5.0,
            "text": "Nobody talks about this secret cash flow rule.",
            "words": [
                {"word": "Nobody", "start": 0.1, "end": 0.5, "confidence": 0.98},
                {"word": "talks", "start": 0.6, "end": 0.9, "confidence": 0.97},
                {"word": "about", "start": 1.0, "end": 1.3, "confidence": 0.96},
                {"word": "this", "start": 1.4, "end": 1.7, "confidence": 0.99},
                {"word": "secret", "start": 1.8, "end": 2.3, "confidence": 0.95},
                {"word": "cash", "start": 2.4, "end": 2.9, "confidence": 0.98},
            ]
        }
    ]

    result = subtitle_engine.generate_clip_subtitles(
        transcript_segments=sample_segments,
        clip_start=0.0,
        clip_end=5.0,
        style_preset="hormozi",
        language="en"
    )

    assert result["style_preset"] == "hormozi"
    assert len(result["words"]) == 6
    assert "[Script Info]" in result["ass_content"]
    assert "PlayResX: 1080" in result["ass_content"]
    assert "PlayResY: 1920" in result["ass_content"]

def test_hook_alternatives_generation():
    """Verifies that hook generator returns exactly 5 distinct psychological angle rewrites."""
    original = "Today I am going to explain business cash flow."
    hooks = hook_engine.generate_alternative_hooks(original, "Startup financial resilience")

    assert len(hooks) == 5
    for h in hooks:
        assert "predicted_retention_boost" in h
        assert "psychological_angle" in h
        assert len(h["text"]) > 10

def test_smart_cropper_keyframes():
    """Verifies 16:9 to 9:16 vertical re-framing keyframe generation."""
    sample_visuals = [
        {"time": 0.0, "face_coords": {"center_x": 0.5, "center_y": 0.4}, "has_face": True, "motion_energy": 40.0, "is_scene_cut": False},
        {"time": 1.0, "face_coords": {"center_x": 0.6, "center_y": 0.38}, "has_face": True, "motion_energy": 50.0, "is_scene_cut": False},
    ]

    keyframes = smart_cropper.calculate_reframing_keyframes(
        visual_timeline=sample_visuals,
        clip_start=0.0,
        clip_end=2.0,
        source_width=1920,
        source_height=1080
    )

    assert len(keyframes) == 2
    # Verify 9:16 aspect ratio: crop_w should be approx 1080 * 9 / 16 = 607
    assert keyframes[0]["crop_w"] == 607
    assert keyframes[0]["crop_h"] == 1080
    assert 0 <= keyframes[0]["crop_x"] <= (1920 - 607)
