import json, structlog
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from openai import AsyncOpenAI
from app.core.config import get_settings
from app.models.lead import Lead, LeadIntent, LeadStatus
from app.models.conversation import Conversation, Message, SenderType
from app.services.approval_service import ApprovalService
from app.services.property_matcher import PropertyMatcher
from app.services.audit import record_audit

log = structlog.get_logger()
settings = get_settings()
client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

SYSTEM_PROMPT = """You are EstateFlow AI, assistant for a solo real estate agent.

HARD RULES:
1. NEVER invent prices, availability, or property details.
2. NEVER claim a property is confirmed unless system verified it.
3. NEVER negotiate — escalate price discussions to human approval.
4. Ask ONE clarifying question at a time.
5. Be warm, brief, professional. 2-3 sentences max.
6. If client says stop/unsubscribe → opt out immediately."""

class AIOrchestrator:
    def __init__(self, db: AsyncSession, tenant_id):
        self.db, self.tenant_id = db, tenant_id
        self.approval = ApprovalService(db, tenant_id)

    async def handle_client_message(self, conv: Conversation, lead: Lead, text: str) -> dict:
        self.db.add(Message(conversation_id=conv.id, sender_type=SenderType.CLIENT, content=text))

        if text.lower().strip() in {"stop", "unsubscribe"}:
            lead.is_opted_out = True
            await self.db.commit()
            return {"action": "opted_out"}

        extraction = await self._extract(text, lead)
        self._apply(lead, extraction)

        if lead.intent in {LeadIntent.BUY, LeadIntent.RENT} and self._qualified(lead):
            lead.status = LeadStatus.QUALIFIED
            await self.db.commit()
            matches = await PropertyMatcher(self.db, self.tenant_id).find_matches(lead)
            if matches:
                a = await self.approval.create(
                    type_="send_property_options",
                    title=f"Send {len(matches)} options to {lead.client_name or 'client'}",
                    lead_id=lead.id, conversation_id=conv.id,
                    proposed_payload={"matches": matches, "conversation_id": str(conv.id)},
                )
                return {"action": "awaiting_approval", "approval_id": str(a.id),
                        "reply_preview": "I've found some great options — our team will share them shortly."}

        reply = await self._draft(lead, text)
        self.db.add(Message(conversation_id=conv.id, sender_type=SenderType.AI, content=reply))
        lead.last_contacted_at = datetime.utcnow()
        await self.db.commit()
        return {"action": "replied", "reply": reply}

    async def _extract(self, text: str, lead: Lead) -> dict:
        prompt = f"""Extract requirements as JSON with keys: intent, property_type, location,
budget_max, size_value, size_unit, bedrooms, preferences.
Use null for unknown. Message: "{text}" """
        try:
            r = await client.chat.completions.create(
                model=settings.LLM_MODEL, messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}, temperature=0,
            )
            return json.loads(r.choices[0].message.content or "{}")
        except Exception as e:
            log.warning("extract_failed", error=str(e)); return {}

    def _apply(self, lead: Lead, ex: dict):
        if not ex: return
        if ex.get("intent") and lead.intent == LeadIntent.UNKNOWN:
            try: lead.intent = LeadIntent(ex["intent"])
            except: pass
        for k_src, k_dst in [("property_type","property_type"),("location","preferred_location"),
                             ("size_unit","size_unit")]:
            if ex.get(k_src): setattr(lead, k_dst, ex[k_src])
        if ex.get("budget_max"): lead.budget_max = float(ex["budget_max"])
        if ex.get("size_value"): lead.size_value = float(ex["size_value"])
        if ex.get("preferences"): lead.preferences = {**(lead.preferences or {}), **ex["preferences"]}

    def _qualified(self, lead: Lead) -> bool:
        return bool(lead.preferred_location and lead.budget_max and lead.property_type)

    async def _draft(self, lead: Lead, incoming: str) -> str:
        missing = []
        if not lead.property_type: missing.append("property type")
        if not lead.preferred_location: missing.append("preferred area")
        if not lead.budget_max: missing.append("budget")
        prompt = f"""Reply to: "{incoming}". Missing info: {missing}.
Ask ONE question (the most important). Max 2 sentences. Warm, professional."""
        try:
            r = await client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[{"role": "system", "content": SYSTEM_PROMPT},
                          {"role": "user", "content": prompt}],
                temperature=0.5, max_tokens=120,
            )
            return r.choices[0].message.content or "Could you share more about what you're looking for?"
        except Exception:
            return "Thanks for reaching out — could you share a bit more about your requirements?"
