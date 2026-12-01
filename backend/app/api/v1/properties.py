from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from datetime import datetime
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.property import Property, PropertyType, PropertyPurpose, PropertyStatus

router = APIRouter()

class PropertyIn(BaseModel):
    title: str
    description: str | None = None
    property_type: PropertyType
    purpose: PropertyPurpose
    price: float
    location_city: str
    location_society: str | None = None
    size_value: float | None = None
    size_unit: str | None = None
    bedrooms: int | None = None
    bathrooms: int | None = None
    features: dict = {}

def _d(p: Property):
    return {"id": str(p.id), "title": p.title, "property_type": p.property_type.value,
            "purpose": p.purpose.value, "status": p.status.value, "price": p.price,
            "location_city": p.location_city, "location_society": p.location_society,
            "size_value": p.size_value, "size_unit": p.size_unit,
            "is_price_confirmed": p.is_price_confirmed,
            "is_availability_confirmed": p.is_availability_confirmed}

@router.get("")
async def list_(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    res = await db.execute(select(Property).where(Property.tenant_id == user.tenant_id)
                           .order_by(Property.created_at.desc()).limit(500))
    return [_d(p) for p in res.scalars().all()]

@router.post("")
async def create_(body: PropertyIn, db: AsyncSession = Depends(get_db),
                  user: User = Depends(get_current_user)):
    p = Property(tenant_id=user.tenant_id, **body.model_dump(), status=PropertyStatus.UNVERIFIED)
    db.add(p); await db.commit(); await db.refresh(p)
    return _d(p)

@router.post("/{pid}/verify")
async def verify_(pid: UUID, db: AsyncSession = Depends(get_db),
                  user: User = Depends(get_current_user)):
    p = await db.get(Property, pid)
    if not p or p.tenant_id != user.tenant_id: raise HTTPException(404)
    p.is_price_confirmed = True
    p.is_availability_confirmed = True
    p.last_verified_at = datetime.utcnow()
    p.status = PropertyStatus.ACTIVE
    await db.commit(); await db.refresh(p)
    return _d(p)
