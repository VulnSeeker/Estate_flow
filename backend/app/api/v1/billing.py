from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.config import get_settings
from app.api.deps import get_current_user
from app.models.user import User
from app.models.tenant import Tenant

router = APIRouter()
settings = get_settings()

@router.post("/checkout")
async def create_checkout(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    if not settings.STRIPE_SECRET_KEY: raise HTTPException(503, "Billing not configured")
    import stripe
    stripe.api_key = settings.STRIPE_SECRET_KEY
    tenant = await db.get(Tenant, user.tenant_id)
    if not tenant.stripe_customer_id:
        c = stripe.Customer.create(email=user.email, name=tenant.name)
        tenant.stripe_customer_id = c.id
        await db.commit()
    session = stripe.checkout.Session.create(
        customer=tenant.stripe_customer_id,
        mode="subscription",
        line_items=[{"price": settings.STRIPE_PRICE_PRO, "quantity": 1}],
        success_url=f"{settings.FRONTEND_URL}/settings?billing=success",
        cancel_url=f"{settings.FRONTEND_URL}/settings?billing=cancel",
    )
    return {"checkout_url": session.url}
