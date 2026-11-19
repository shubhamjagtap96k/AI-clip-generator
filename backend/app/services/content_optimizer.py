import json
from typing import Dict, Any, List
from backend.app.core.config import settings

try:
    import structlog
    logger = structlog.get_logger(__name__)
except ImportError:
    import logging
    logger = logging.getLogger(__name__)

class ContentOptimizer:
    """
    Automated Social Optimization Engine.
    Synthesizes 10 high-ranking, algorithm-optimized variants including:
    - YouTube Shorts Titles (click-worthy, high CTR)
    - SEO Descriptions
    - Viral Hashtags (#shorts, #viral, niche tags)
    - Targeted Keywords
    - High-contrast Thumbnail Hook Overlay Text
    """

    def generate_10_variants(
        self,
        clip_transcript: str,
        video_title: str,
        key_lesson: str = ""
    ) -> List[Dict[str, Any]]:
        """
        Generates 10 distinct metadata packs for A/B testing and multi-platform distribution.
        """
        if settings.OPENAI_API_KEY:
            try:
                from openai import OpenAI
                client = OpenAI(api_key=settings.OPENAI_API_KEY)

                prompt = f"""
You are the world's leading YouTube Shorts and Reels algorithm strategist.
Create 10 distinct viral distribution variants for this 25-second short clip.

Original Title: "{video_title}"
Clip Lesson: "{key_lesson}"
Transcript: "{clip_transcript[:500]}"

For EACH of the 10 variants, provide:
1. shorts_title: Punchy CTR title with emoji (under 60 chars)
2. seo_description: Engaging SEO description with call to action
3. hashtags: 5-8 trending viral hashtags
4. keywords: 5-8 relevant searchable tags
5. thumbnail_text: 2-4 words of shocking thumbnail text

Return a JSON array of exactly 10 variant objects.
"""
                resp = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {"role": "system", "content": "You are a master social media growth hacker outputting JSON."},
                        {"role": "user", "content": prompt}
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.8
                )
                data = json.loads(resp.choices[0].message.content)
                variants = data.get("variants") or (list(data.values())[0] if isinstance(list(data.values())[0], list) else [])
                if len(variants) == 10:
                    return variants
            except Exception as e:
                logger.error("content_optimizer_llm_failed", error=str(e))

        # Algorithmic fallback generating 10 high-performance variants
        base_titles = [
            "Nobody Talks About This Brutal Truth 🤯",
            "This 1 Mistake Will Ruin You in 2026 ❌",
            "The Real Reason Why 99% Fail (Pay Attention) ⚠️",
            "How We Survived When Everyone Said It's Over 🚀",
            "Stop Making This Rookie Mistake Right Now 🛑",
            "The 20-Second Rule That Changed Everything 💡",
            "What Millionaires Won't Tell You About Cash Flow 💰",
            "This Single Lesson Took Me 10 Years to Learn 🧠",
            "Why Hard Work Is NOT What Gets You Ahead ⚡",
            "The Greatest Business Secret Nobody Shares 📈"
        ]

        thumbnail_texts = [
            "THEY LIED.",
            "DO THIS INSTEAD!",
            "BIGGEST MISTAKE!",
            "NEVER DO THIS ❌",
            "DON'T MISS THIS",
            "THE SECRET 🔑",
            "PAY ATTENTION ⚠️",
            "SHOCKING TRUTH",
            "WHY YOU'RE BROKE",
            "SAVE THIS NOW"
        ]

        variants = []
        for i in range(10):
            t = base_titles[i]
            tt = thumbnail_texts[i]
            variants.append({
                "variant_index": i + 1,
                "shorts_title": t,
                "seo_description": f"{t}\n\nIn this video, we break down why most people struggle and the single mindset shift you need right now. Follow for daily game-changing insights!\n\n#shorts #entrepreneur #success #mindset #growth",
                "hashtags": ["#shorts", "#viral", "#growth", "#success", "#entrepreneur", "#business", "#motivation"],
                "keywords": ["shorts", "viral video", "business advice", "money tips", "productivity", "mindset shift"],
                "thumbnail_text": tt
            })

        return variants

content_optimizer = ContentOptimizer()
