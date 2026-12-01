from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.core.database import Base, engine
from app.api.v1 import auth, leads, properties, approvals, conversations, voice, analytics, billing, webhooks

configure_logging()
settings = get_settings()
app = FastAPI(title=settings.APP_NAME, version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=[settings.FRONTEND_URL],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
async def health(): return {"status": "ok"}

for r, p in [(auth, "/api/v1/auth"), (leads, "/api/v1/leads"),
             (properties, "/api/v1/properties"), (approvals, "/api/v1/approvals"),
             (conversations, "/api/v1/conversations"), (voice, "/api/v1/voice"),
             (analytics, "/api/v1/analytics"), (billing, "/api/v1/billing"),
             (webhooks, "/api/v1/webhooks")]:
    app.include_router(r.router, prefix=p, tags=[p.split("/")[-1]])
