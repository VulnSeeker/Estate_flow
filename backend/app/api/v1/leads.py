from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.lead import Lead, LeadIntent, LeadStatus, LeadSource

router = APIRouter()

class LeadIn(BaseModel):
    client_name: str | None = None
    client_phone: str | None = None
    client_email: str | None = None
    intent: LeadIntent = LeadIntent.UNKNOWN
    source: LeadSource = LeadSource.MANUAL
    preferred_location: str | None = None
    budget_max: float | None = None
    property_type: str | None = None

def _d(l: Lead):
    return {"id": str(l.id), "client_name": l.client_name, "client_phone": l.client_phone,
            "intent": l.intent.value, "status": l.status.value, "source": l.source.value,
            "preferred_location": l.preferred_location, "budget_max": l.budget_max,
            "property_type": l.property_type, "created_at": l.created_at.isoformat(),
            "last_contacted_at": l.last_contacted_at.isoformat() if l.last_contacted_at else None}

@router.get("")
async def list_(status: str | None = None, db: AsyncSession = Depends(get_db),
                user: User = Depends(get_current_user)):
    stmt = select(Lead).where(Lead.tenant_id == user.tenant_id).order_by(Lead.created_at.desc())
    if status: stmt = stmt.where(Lead.status == LeadStatus(status))
    res = await db.execute(stmt.limit(200))
    return [_d(l) for l in res.scalars().all()]

@router.post("")
async def create_(body: LeadIn, db: AsyncSession = Depends(get_db),
                  user: User = Depends(get_current_user)):
    lead = Lead(tenant_id=user.tenant_id, **body.model_dump())
    db.add(lead); await db.commit(); await db.refresh(lead)
    return _d(lead)

@router.get("/{lead_id}")
async def get_(lead_id: UUID, db: AsyncSession = Depends(get_db),
               user: User = Depends(get_current_user)):
    lead = await db.get(Lead, lead_id)
    if not lead or lead.tenant_id != user.tenant_id: raise HTTPException(404)
    return _d(lead)
