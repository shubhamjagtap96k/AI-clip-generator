from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.app.api.deps import get_db, get_current_user, AuthenticatedUser
from backend.app.schemas.hook import HookRewriteRequest, HookRewriteResponse, HookOption
from backend.app.models.clip import Clip
from backend.app.services.hook_engine import hook_engine

router = APIRouter()

@router.post("/rewrite", response_model=HookRewriteResponse)
async def generate_alternative_hooks(
    req: HookRewriteRequest,
    db: AsyncSession = Depends(get_db),
    user: AuthenticatedUser = Depends(get_current_user)
):
    """
    Rewrites the first 3 seconds of a clip to generate 5 high-converting alternative hooks
    leveraging curiosity gaps, pattern interrupts, and loss aversion.
    """
    stmt = select(Clip).where(Clip.id == req.clip_id)
    res = await db.execute(stmt)
    clip = res.scalar_one_or_none()
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")

    original = clip.original_hook or "Original hook"
    rewrites_data = hook_engine.generate_alternative_hooks(
        original_hook=original,
        clip_summary=clip.viral_reasoning or "",
        target_audience=req.target_audience
    )

    clip.hook_variations = rewrites_data
    await db.commit()

    options = [
        HookOption(
            index=r["index"],
            text=r["text"],
            psychological_angle=r["psychological_angle"],
            predicted_retention_boost=r["predicted_retention_boost"]
        ) for r in rewrites_data
    ]

    return HookRewriteResponse(
        original_hook=original,
        rewrites=options
    )
