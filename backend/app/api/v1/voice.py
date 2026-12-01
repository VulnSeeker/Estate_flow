from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.voice_consent import VoiceConsent
from app.services.voice_service import VoiceService

router = APIRouter()

CONSENT_TEXT = """I authorize EstateFlow AI to create a synthetic model of my voice and use it
for client communications on WhatsApp, phone calls, and website chat. I understand:
1. AI-generated audio will always be disclosed as AI-generated to clients.
2. I can revoke consent anytime; the voice model will be deleted within 7 days.
3. The voice belongs to me and I am 18+ years old.
4. Data is retained per EstateFlow's privacy policy."""

@router.get("/consent-text")
async def consent_text(): return {"text": CONSENT_TEXT, "version": "v1.0"}

@router.post("/consent")
async def sign_consent(request: Request, db: AsyncSession = Depends(get_db),
                       user: User = Depends(get_current_user)):
    client_ip = request.client.host if request.client else None
    consent = VoiceConsent(
        tenant_id=user.tenant_id, user_id=user.id, consent_version="v1.0",
        scope={"channels": ["whatsapp", "phone", "website"], "languages": ["en", "ur"]},
        ip_address=client_ip,
    )
    db.add(consent)
    user.voice_consent_signed_at = datetime.utcnow()
    await db.commit(); await db.refresh(consent)
    return {"consent_id": str(consent.id), "signed_at": consent.signed_at.isoformat()}

@router.post("/clone")
async def clone_voice(
    samples: list[UploadFile] = File(...),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if not user.voice_consent_signed_at:
        raise HTTPException(400, "Voice consent not signed — cannot clone")
    if len(samples) < 3:
        raise HTTPException(400, "Upload at least 3 audio samples (30s–2min each)")
    files = []
    for s in samples:
        content = await s.read()
        if len(content) > 25 * 1024 * 1024: raise HTTPException(400, "Sample > 25MB")
        files.append((s.filename, content))
    try:
        voice_id = await VoiceService(db, user.tenant_id).clone_voice(user, files)
        return {"voice_id": voice_id, "status": "processing"}
    except ValueError as e:
        raise HTTPException(400, str(e))

@router.post("/preview")
async def preview_voice(payload: dict, db: AsyncSession = Depends(get_db),
                        user: User = Depends(get_current_user)):
    text = payload.get("text", "Hello, this is a preview of your AI voice assistant.")
    try:
        audio = await VoiceService(db, user.tenant_id).generate_speech(user, text)
        import base64
        return {"audio_url": "data:audio/mpeg;base64," + base64.b64encode(audio).decode()}
    except ValueError as e:
        raise HTTPException(400, str(e))

@router.delete("/revoke")
async def revoke(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    await VoiceService(db, user.tenant_id).revoke_voice(user)
    return {"status": "revoked", "voice_deleted": True}
