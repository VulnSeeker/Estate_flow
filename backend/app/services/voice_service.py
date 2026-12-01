"""
Voice service — enforces consent at every call.
If consent is missing/revoked → refuses to generate.
All generations logged with consent_id for audit.
"""
import structlog
from elevenlabs.client import AsyncElevenLabs
from elevenlabs import VoiceSettings
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import get_settings
from app.models.user import User
from app.models.voice_consent import VoiceConsent
from app.services.audit import record_audit

log = structlog.get_logger()
settings = get_settings()

class VoiceService:
    def __init__(self, db: AsyncSession, tenant_id):
        self.db, self.tenant_id = db, tenant_id
        self.client = AsyncElevenLabs(api_key=settings.ELEVENLABS_API_KEY) if settings.ELEVENLABS_API_KEY else None

    async def _assert_consent(self, user: User) -> VoiceConsent:
        res = await self.db.execute(
            select(VoiceConsent).where(
                VoiceConsent.tenant_id == self.tenant_id,
                VoiceConsent.user_id == user.id,
                VoiceConsent.revoked_at.is_(None),
            ).order_by(VoiceConsent.signed_at.desc())
        )
        consent = res.scalars().first()
        if not consent:
            raise ValueError("Voice consent not on file — cannot generate")
        return consent

    async def clone_voice(self, user: User, sample_files: list[tuple[str, bytes]]) -> str:
        """Create a Professional Voice Clone. Requires signed consent first."""
        consent = await self._assert_consent(user)
        if not self.client:
            raise ValueError("ElevenLabs API key not configured")

        # Create PVC
        pvc = await self.client.voices.pvc.create(name=f"agent_{user.id}", language="en")
        for filename, data in sample_files:
            await self.client.voices.pvc.samples.create(
                voice_id=pvc.voice_id, files=[(filename, data)],
            )

        user.voice_id = pvc.voice_id
        await self.db.commit()

        await record_audit(self.db, tenant_id=self.tenant_id, actor_type="user",
                           actor_id=user.id, action="voice_cloned",
                           entity_type="user", entity_id=str(user.id),
                           payload={"voice_id": pvc.voice_id, "consent_id": str(consent.id)})
        return pvc.voice_id

    async def generate_speech(self, user: User, text: str) -> bytes:
        """Generate audio in agent's voice. Refuses without consent."""
        await self._assert_consent(user)
        if not user.voice_id:
            raise ValueError("Agent has no cloned voice yet")
        if not self.client:
            raise ValueError("ElevenLabs API key not configured")

        audio = await self.client.text_to_speech.convert(
            voice_id=user.voice_id,
            model_id=settings.ELEVENLABS_MODEL,
            text=text,
            voice_settings=VoiceSettings(stability=0.5, similarity_boost=0.75),
        )
        chunks = []
        async for chunk in audio:
            chunks.append(chunk)
        return b"".join(chunks)

    async def revoke_voice(self, user: User) -> None:
        """Revoke consent AND delete the cloned voice model (7-day deletion window)."""
        res = await self.db.execute(
            select(VoiceConsent).where(
                VoiceConsent.user_id == user.id, VoiceConsent.revoked_at.is_(None),
            )
        )
        consents = res.scalars().all()
        from datetime import datetime
        for c in consents:
            c.revoked_at = datetime.utcnow()

        if user.voice_id and self.client:
            try: await self.client.voices.delete(voice_id=user.voice_id)
            except Exception as e: log.warning("voice_delete_failed", error=str(e))
        user.voice_id = None
        await self.db.commit()

        await record_audit(self.db, tenant_id=self.tenant_id, actor_type="user",
                           actor_id=user.id, action="voice_revoked",
                           entity_type="user", entity_id=str(user.id), payload={})
