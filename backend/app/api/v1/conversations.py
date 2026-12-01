from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.lead import Lead, LeadSource, LeadIntent
from app.models.conversation import Conversation, Message, Channel
from app.services.ai_orchestrator import AIOrchestrator

router = APIRouter()

class InboundIn(BaseModel):
    lead_id: UUID | None = None
    channel: Channel = Channel.MANUAL
    client_phone: str | None = None
    content: str

@router.post("/inbound")
async def inbound(body: InboundIn, db: AsyncSession = Depends(get_db),
                  user: User = Depends(get_current_user)):
    lead = None
    if body.lead_id:
        lead = await db.get(Lead, body.lead_id)
        if lead and lead.tenant_id != user.tenant_id: lead = None
    elif body.client_phone:
        res = await db.execute(select(Lead).where(
            Lead.tenant_id == user.tenant_id, Lead.client_phone == body.client_phone))
        lead = res.scalar_one_or_none()
    if not lead:
        lead = Lead(tenant_id=user.tenant_id, client_phone=body.client_phone,
                    source=LeadSource(body.channel.value), intent=LeadIntent.UNKNOWN)
        db.add(lead); await db.commit(); await db.refresh(lead)

    res = await db.execute(select(Conversation).where(
        Conversation.tenant_id == user.tenant_id,
        Conversation.lead_id == lead.id, Conversation.channel == body.channel))
    conv = res.scalar_one_or_none()
    if not conv:
        conv = Conversation(tenant_id=user.tenant_id, lead_id=lead.id, channel=body.channel)
        db.add(conv); await db.commit(); await db.refresh(conv)

    result = await AIOrchestrator(db, user.tenant_id).handle_client_message(conv, lead, body.content)
    return {"lead_id": str(lead.id), "conversation_id": str(conv.id), "result": result}

@router.get("/{cid}/messages")
async def messages(cid: UUID, db: AsyncSession = Depends(get_db),
                   user: User = Depends(get_current_user)):
    conv = await db.get(Conversation, cid)
    if not conv or conv.tenant_id != user.tenant_id: raise HTTPException(404)
    res = await db.execute(select(Message).where(Message.conversation_id == cid)
                           .order_by(Message.created_at.asc()))
    return [{"id": str(m.id), "sender_type": m.sender_type.value, "content": m.content,
             "audio_url": m.audio_url, "created_at": m.created_at.isoformat()}
            for m in res.scalars().all()]
