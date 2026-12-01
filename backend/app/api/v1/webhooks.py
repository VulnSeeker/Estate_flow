from fastapi import APIRouter, Request, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.tenant import Tenant

router = APIRouter()

@router.post("/stripe")
async def stripe_webhook(request: Request, db: AsyncSession = Depends(get_db)):
    import stripe
    from app.core.config import get_settings
    settings = get_settings()
    payload = await request.body()
    sig = request.headers.get("stripe-signature")
    try:
        event = stripe.Webhook.construct_event(payload, sig, settings.STRIPE_WEBHOOK_SECRET)
    except Exception: raise HTTPException(400, "Bad signature")
    if event["type"] == "checkout.session.completed":
        s = event["data"]["object"]
        from sqlalchemy import select
        from app.models.tenant import Plan
        res = await db.execute(select(Tenant).where(Tenant.stripe_customer_id == s["customer"]))
        t = res.scalar_one_or_none()
        if t:
            t.stripe_subscription_id = s["subscription"]; t.plan = Plan.PRO
            await db.commit()
    return {"received": True}
