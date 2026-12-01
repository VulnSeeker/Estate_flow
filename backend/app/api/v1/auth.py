from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, EmailStr
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
from app.core.database import get_db
from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import User, UserRole
from app.models.tenant import Tenant, Plan

router = APIRouter()

class SignupIn(BaseModel):
    email: EmailStr
    full_name: str
    password: str
    business_name: str

class LoginIn(BaseModel):
    email: EmailStr
    password: str

@router.post("/signup")
async def signup(body: SignupIn, db: AsyncSession = Depends(get_db)):
    slug = body.business_name.lower().replace(" ", "-")[:50] + "-" + body.email.split("@")[0][:10]
    existing = await db.execute(select(Tenant).where(Tenant.slug == slug))
    if existing.scalar_one_or_none():
        raise HTTPException(400, "Slug taken — try a different business name")
    tenant = Tenant(name=body.business_name, slug=slug, plan=Plan.TRIAL,
                    trial_ends_at=datetime.utcnow() + timedelta(days=14))
    db.add(tenant); await db.flush()
    user = User(tenant_id=tenant.id, email=body.email, full_name=body.full_name,
                hashed_password=hash_password(body.password), role=UserRole.OWNER)
    db.add(user); await db.commit(); await db.refresh(user); await db.refresh(tenant)
    token = create_access_token(str(user.id), str(tenant.id), user.role.value)
    return {"access_token": token, "token_type": "bearer",
            "user": {"id": str(user.id), "email": user.email, "full_name": user.full_name,
                     "role": user.role.value},
            "tenant": {"id": str(tenant.id), "name": tenant.name, "slug": tenant.slug,
                       "plan": tenant.plan.value}}

@router.post("/login")
async def login(body: LoginIn, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(User).where(User.email == body.email))
    user = res.scalar_one_or_none()
    if not user or not verify_password(body.password, user.hashed_password):
        raise HTTPException(401, "Invalid credentials")
    tenant = await db.get(Tenant, user.tenant_id)
    token = create_access_token(str(user.id), str(user.tenant_id), user.role.value)
    return {"access_token": token, "token_type": "bearer",
            "user": {"id": str(user.id), "email": user.email, "full_name": user.full_name,
                     "role": user.role.value},
            "tenant": {"id": str(tenant.id), "name": tenant.name, "slug": tenant.slug,
                       "plan": tenant.plan.value}}
