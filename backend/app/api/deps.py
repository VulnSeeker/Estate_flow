from fastapi import Depends, HTTPException, Header
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.core.database import get_db
from app.core.security import decode_token
from app.core.tenant import current_tenant, set_tenant_in_session
from app.models.user import User

async def get_current_user(
    authorization: str = Header(...),
    db: AsyncSession = Depends(get_db),
) -> User:
    if not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing token")
    try:
        payload = decode_token(authorization[7:])
        user_id = UUID(payload["sub"]); tenant_id = UUID(payload["tenant_id"])
    except Exception:
        raise HTTPException(401, "Invalid token")
    user = await db.get(User, user_id)
    if not user or not user.is_active or user.tenant_id != tenant_id:
        raise HTTPException(401, "User inactive")
    current_tenant.set(tenant_id)
    await set_tenant_in_session(db, tenant_id)
    return user
