from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.approval import Approval, ApprovalStatus, ApprovalType
from app.models.conversation import Message, SenderType
from app.services.audit import record_audit

class ApprovalService:
    def __init__(self, db: AsyncSession, tenant_id):
        self.db, self.tenant_id = db, tenant_id

    async def create(self, *, type_: str, title: str, proposed_payload: dict,
                     lead_id=None, property_id=None, conversation_id=None) -> Approval:
        a = Approval(
            tenant_id=self.tenant_id, type=ApprovalType(type_),
            title=title, lead_id=lead_id, property_id=property_id,
            conversation_id=conversation_id, proposed_payload=proposed_payload,
        )
        self.db.add(a); await self.db.commit(); await self.db.refresh(a)
        await record_audit(self.db, tenant_id=self.tenant_id, actor_type="ai",
                           action="approval_created", entity_type="approval",
                           entity_id=str(a.id), payload={"type": type_})
        return a

    async def approve(self, approval_id, reviewer_id, edited_payload=None) -> Approval:
        a = await self.db.get(Approval, approval_id)
        if not a or a.tenant_id != self.tenant_id or a.status != ApprovalStatus.PENDING:
            raise ValueError("Approval not found or not pending")
        a.status = ApprovalStatus.EDITED if edited_payload else ApprovalStatus.APPROVED
        a.final_payload = edited_payload or a.proposed_payload
        a.reviewed_by_id = reviewer_id
        a.reviewed_at = datetime.utcnow()
        await self.db.commit()
        await record_audit(self.db, tenant_id=self.tenant_id, actor_id=reviewer_id,
                           actor_type="user", action="approval_approved",
                           entity_type="approval", entity_id=str(a.id))
        await self._execute(a)
        return a

    async def reject(self, approval_id, reviewer_id, note=None) -> Approval:
        a = await self.db.get(Approval, approval_id)
        if not a or a.tenant_id != self.tenant_id or a.status != ApprovalStatus.PENDING:
            raise ValueError("Approval not found or not pending")
        a.status = ApprovalStatus.REJECTED
        a.reviewed_by_id = reviewer_id
        a.reviewed_at = datetime.utcnow()
        a.review_note = note
        await self.db.commit()
        return a

    async def _execute(self, a: Approval):
        if a.type == ApprovalType.SEND_PROPERTY_OPTIONS:
            await self._dispatch_options(a)
        elif a.type == ApprovalType.SEND_VOICE_REPLY:
            await self._dispatch_voice(a)

    async def _dispatch_options(self, a: Approval):
        conv_id = a.final_payload.get("conversation_id")
        if not conv_id: return
        matches = a.final_payload.get("matches", [])
        body = "Here are options that fit what you're looking for:\n\n"
        for i, m in enumerate(matches, 1):
            tag = "✅ verified" if m.get("is_verified") else "⏳ pending verification"
            body += f"{i}. {m['title']} — {m['price']:,.0f} ({m['location']}, {m['size']}) {tag}\n"
        body += "\nWould you like to schedule a visit?"
        self.db.add(Message(conversation_id=conv_id, sender_type=SenderType.AI, content=body))
        await self.db.commit()

    async def _dispatch_voice(self, a: Approval):
        """Generate audio in agent's voice and attach to message."""
        from app.models.user import User
        from app.services.voice_service import VoiceService
        conv_id = a.final_payload.get("conversation_id")
        text = a.final_payload.get("text", "")
        if not conv_id or not text: return
        agent = await self.db.get(User, a.reviewed_by_id)
        if not agent or not agent.voice_id:
            # Fallback to text-only if voice missing
            self.db.add(Message(conversation_id=conv_id, sender_type=SenderType.AI, content=text))
            await self.db.commit(); return
        try:
            audio_bytes = await VoiceService(self.db, self.tenant_id).generate_speech(agent, text)
            # In production: upload to S3 → url. For demo: base64 data URL
            import base64
            audio_url = "data:audio/mpeg;base64," + base64.b64encode(audio_bytes).decode()
            self.db.add(Message(conversation_id=conv_id, sender_type=SenderType.AI,
                                content=text, audio_url=audio_url))
            await self.db.commit()
        except Exception:
            self.db.add(Message(conversation_id=conv_id, sender_type=SenderType.AI, content=text))
            await self.db.commit()
