from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.lead import Lead, LeadStatus
from app.models.property import Property
from app.models.approval import Approval, ApprovalStatus
from app.models.appointment import Appointment

router = APIRouter()

@router.get("/overview")
async def overview(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    t = user.tenant_id
    leads_total = (await db.execute(select(func.count()).select_from(Lead).where(Lead.tenant_id == t))).scalar()
    leads_new = (await db.execute(select(func.count()).select_from(Lead).where(
        Lead.tenant_id == t, Lead.status == LeadStatus.NEW))).scalar()
    props = (await db.execute(select(func.count()).select_from(Property).where(Property.tenant_id == t))).scalar()
    pending = (await db.execute(select(func.count()).select_from(Approval).where(
        Approval.tenant_id == t, Approval.status == ApprovalStatus.PENDING))).scalar()
    appts = (await db.execute(select(func.count()).select_from(Appointment).where(
        Appointment.tenant_id == t))).scalar()
    return {"leads_total": leads_total, "leads_new": leads_new,
            "properties": props, "pending_approvals": pending, "appointments": appts}
