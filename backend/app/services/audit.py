from sqlalchemy.ext.asyncio import AsyncSession
from app.models.audit import AuditLog

async def record_audit(db: AsyncSession, *, tenant_id, actor_type: str, action: str,
                       actor_id=None, entity_type=None, entity_id=None, payload=None):
    db.add(AuditLog(
        tenant_id=tenant_id, actor_type=actor_type, actor_id=actor_id,
        action=action, entity_type=entity_type, entity_id=entity_id,
        payload=payload or {},
    ))
    await db.commit()
