from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.approval import Approval, ApprovalStatus
from app.services.approval_service import ApprovalService

router = APIRouter()

class ApproveIn(BaseModel):
    edited_payload: dict | None = None

class RejectIn(BaseModel):
    note: str | None = None

def _d(a: Approval):
    return {"id": str(a.id), "type": a.type.value, "status": a.status.value,
            "title": a.title, "proposed_payload": a.proposed_payload,
            "final_payload": a.final_payload,
            "lead_id": str(a.lead_id) if a.lead_id else None,
            "created_at": a.created_at.isoformat()}

@router.get("")
async def list_(status: str = "pending", db: AsyncSession = Depends(get_db),
                user: User = Depends(get_current_user)):
    stmt = select(Approval).where(
        Approval.tenant_id == user.tenant_id,
        Approval.status == ApprovalStatus(status),
    ).order_by(Approval.created_at.desc())
    res = await db.execute(stmt.limit(200))
    return [_d(a) for a in res.scalars().all()]

@router.post("/{aid}/approve")
async def approve(aid: UUID, body: ApproveIn, db: AsyncSession = Depends(get_db),
                  user: User = Depends(get_current_user)):
    try:
        a = await ApprovalService(db, user.tenant_id).approve(aid, user.id, body.edited_payload)
        return _d(a)
    except ValueError as e: raise HTTPException(400, str(e))

@router.post("/{aid}/reject")
async def reject(aid: UUID, body: RejectIn, db: AsyncSession = Depends(get_db),
                 user: User = Depends(get_current_user)):
    try:
        a = await ApprovalService(db, user.tenant_id).reject(aid, user.id, body.note)
        return _d(a)
    except ValueError as e: raise HTTPException(400, str(e))
