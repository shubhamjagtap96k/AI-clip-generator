from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.api.deps import get_db, get_current_user, AuthenticatedUser
from backend.app.models.user import Subscription, PlanTier

router = APIRouter()

PLANS = [
    {
        "id": "free",
        "name": "Free",
        "price_monthly": 0,
        "video_limit": 3,
        "features": [
            "3 long videos / month",
            "Up to 5 shorts per video",
            "720p & 1080p Export (30fps)",
            "Alex Hormozi & MrBeast styles",
            "Standard AI viral scoring",
            "Watermark on exports"
        ]
    },
    {
        "id": "starter",
        "name": "Starter",
        "price_monthly": 19,
        "video_limit": 30,
        "features": [
            "30 long videos / month",
            "Up to 10 shorts per video",
            "1080p Full HD (60fps)",
            "All 5 viral subtitle styles",
            "Hook Improvement AI (5 variants)",
            "Automated B-Roll generation",
            "No watermark"
        ]
    },
    {
        "id": "creator",
        "name": "Creator",
        "price_monthly": 49,
        "popular": True,
        "video_limit": 100,
        "features": [
            "100 long videos / month",
            "Unlimited shorts generation",
            "60 FPS cinema quality rendering",
            "Multi-language subtitles (8 languages)",
            "Auto sponsor & silence removal",
            "10x SEO title & hashtag generator",
            "Priority GPU render queue"
        ]
    },
    {
        "id": "agency",
        "name": "Agency",
        "price_monthly": 99,
        "video_limit": -1, # Unlimited
        "features": [
            "Unlimited long videos",
            "Multi-user Team Workspace (up to 10 seats)",
            "Custom branding & typography presets",
            "Bulk batch processing (10 URLs at once)",
            "Dedicated rendering instances",
            "API Access & Zapier integration",
            "24/7 VIP priority support"
        ]
    }
]

@router.get("/plans")
async def get_plans():
    """Returns available subscription tiers and feature matrices."""
    return {"plans": PLANS}

@router.get("/current")
async def get_current_subscription(
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Retrieves current user subscription status and monthly usage."""
    stmt = select(Subscription).where(Subscription.user_id == user.user_id)
    res = await db.execute(stmt)
    sub = res.scalar_one_or_none()

    if not sub:
        return {
            "tier": "free",
            "plan_name": "Free Plan",
            "videos_used": 1,
            "videos_limit": 3,
            "is_active": True
        }

    return {
        "tier": sub.plan_tier.value,
        "plan_name": sub.plan_tier.value.title(),
        "videos_used": sub.videos_processed_this_month,
        "videos_limit": sub.monthly_video_limit,
        "is_active": sub.is_active
    }

@router.post("/checkout")
async def create_checkout_session(
    plan_tier: str,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """Generates a Stripe Checkout session URL for upgrading plans."""
    tier = plan_tier.lower()
    valid_tiers = ["starter", "creator", "agency"]
    if tier not in valid_tiers:
        raise HTTPException(status_code=400, detail="Invalid plan tier for checkout")

    # In production, invokes stripe.checkout.Session.create(...)
    checkout_url = f"https://checkout.stripe.com/c/pay/cs_test_mock_shortify_{tier}"
    return {
        "checkout_url": checkout_url,
        "tier": tier,
        "status": "ready"
    }
