"""
Tenant context — enforced at DB session level via SET LOCAL.
Any query without a tenant_id filter is a bug; we catch it in dev by
requiring the tenant variable to be set before any business query runs.
"""
from contextvars import ContextVar
from uuid import UUID
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

current_tenant: ContextVar[UUID | None] = ContextVar("current_tenant", default=None)

async def set_tenant_in_session(db: AsyncSession, tenant_id: UUID) -> None:
    await db.execute(text("SET LOCAL app.tenant_id = :tid"), {"tid": str(tenant_id)})

def tenant_scope():
    tid = current_tenant.get()
    if tid is None:
        raise RuntimeError("Tenant context not set — refusing to run business query")
    return tid
