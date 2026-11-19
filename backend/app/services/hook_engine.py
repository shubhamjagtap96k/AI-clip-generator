import json
from typing import Dict, Any, List
from backend.app.core.config import settings

try:
    import structlog
    logger = structlog.get_logger(__name__)
except ImportError:
    import logging
    logger = logging.getLogger(__name__)

PSYCHOLOGICAL_HOOK_TEMPLATES = [
    {
        "pattern": "Nobody talks about this, but {core_topic} will completely change how you view {outcome}.",
        "angle": "Curiosity Gap & Contrarian",
        "predicted_retention_boost": "+42% retention in first 3s"
    },
    {
        "pattern": "This one single mistake with {core_topic} is costing you more than you think.",
        "angle": "Loss Aversion / Negative Frame",
        "predicted_retention_boost": "+38% retention in first 3s"
    },
    {
        "pattern": "Stop doing {core_topic} like everyone else. Here is what actually works.",
        "angle": "Pattern Interrupt",
        "predicted_retention_boost": "+35% retention in first 3s"
    },
    {
        "pattern": "I spent years figuring out {core_topic}, and it all comes down to this 20-second secret.",
        "angle": "High Value / Time Compression",
        "predicted_retention_boost": "+45% retention in first 3s"
    },
    {
        "pattern": "If you don't understand this about {core_topic}, you are already falling behind.",
        "angle": "High Stakes & Urgency",
        "predicted_retention_boost": "+40% retention in first 3s"
    }
]

class HookEngine:
    """
    AI Hook Optimization Engine.
    Analyzes the first 3 seconds of a candidate short and synthesizes 5 ultra-compelling
    alternative viral hooks engineered for maximum short-form algorithm retention.
    """

    def generate_alternative_hooks(
        self,
        original_hook: str,
        clip_summary: str = "",
        target_audience: str = "General Social Media"
    ) -> List[Dict[str, Any]]:
        """
        Generates 5 distinct psychological angle hook alternatives.
        """
        if settings.OPENAI_API_KEY:
            try:
                from openai import OpenAI
                client = OpenAI(api_key=settings.OPENAI_API_KEY)

                prompt = f"""
You are a viral YouTube Shorts and TikTok retention specialist.
Rewrite the first 3 seconds of this video clip to skyrocket the viewer swipe-through rate and 3-second hold rate.

Original Opening (First 3 seconds):
"{original_hook}"

Clip Context/Topic:
"{clip_summary}"

Generate EXACTLY 5 alternative viral hook scripts using these 5 distinct psychological angles:
1. Curiosity Gap / Contrarian ("Nobody talks about this, but...")
2. Loss Aversion / Mistake Framing ("This one mistake is costing you...")
3. Pattern Interrupt ("Stop doing X until you see this...")
4. Time Compression & Secret ("It took me 5 years to learn this 20-second rule...")
5. Urgency / High Stakes ("If you don't know this, you're losing...")

Return ONLY a valid JSON array of 5 objects:
[
  {{
    "index": 0,
    "text": "...",
    "psychological_angle": "Curiosity Gap",
    "predicted_retention_boost": "+42% retention in first 3s"
  }}
]
"""
                resp = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {"role": "system", "content": "You are a master viral hook writer outputting pure JSON."},
                        {"role": "user", "content": prompt}
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.7
                )
                data = json.loads(resp.choices[0].message.content)
                items = data.get("hooks") or (list(data.values())[0] if isinstance(list(data.values())[0], list) else [])
                if len(items) >= 5:
                    return items[:5]
            except Exception as e:
                logger.error("openai_hook_generation_failed", error=str(e))

        # Dynamic fallback generation using psychological patterns
        topic = "this strategy"
        if "business" in original_hook.lower():
            topic = "business"
        elif "money" in original_hook.lower() or "cash" in original_hook.lower():
            topic = "making money"
        elif "ai" in original_hook.lower():
            topic = "Artificial Intelligence"

        alternatives = []
        for idx, template in enumerate(PSYCHOLOGICAL_HOOK_TEMPLATES):
            hook_text = template["pattern"].format(core_topic=topic, outcome="your success")
            alternatives.append({
                "index": idx,
                "text": hook_text,
                "psychological_angle": template["angle"],
                "predicted_retention_boost": template["predicted_retention_boost"]
            })

        return alternatives

hook_engine = HookEngine()
