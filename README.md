<div align="center">

# EstateFlow AI

**AI-powered operations & client handling system for real estate agents.**

Turns WhatsApp inquiries into qualified leads, matches them with verified properties,
books viewings, and keeps a human in control of every decision that matters.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)](https://react.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)](https://postgresql.org)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose)
[![License](https://img.shields.io/badge/license-Commercial-blue)](#license)

</div>

---

## Table of Contents

- [Why EstateFlow](#why-estateflow)
- [What It Does](#what-it-does)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Quickstart](#quickstart)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [API Reference](#api-reference)
- [Human-in-the-Loop Model](#human-in-the-loop-model)
- [Data Model](#data-model)
- [Deployment](#deployment)
- [Pricing & Tiers](#pricing--tiers)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Why EstateFlow

Solo real estate agents lose deals not because they're bad at closing — but because they can't answer 40 WhatsApp messages at 11pm. Every missed inquiry is a missed commission. Every forgotten follow-up is a client signed by a competitor.

EstateFlow AI is the digital teammate that answers every message, qualifies every lead, matches every property, and follows up relentlessly — while keeping the agent firmly in control of anything that touches money or reputation.

**The core bet:** AI should handle 90% of the work, and the human should approve the 10% that decides whether a deal closes.

---

## What It Does

### For the agent

- **24/7 AI receptionist** — replies to WhatsApp, Instagram, website, and phone inquiries within seconds
- **Automatic lead qualification** — extracts intent, budget, area, size, and preferences from natural conversation
- **Property matching engine** — ranks available listings by fit, not just price
- **Follow-up automation** — timed reminders, no client ever goes cold
- **Approval Center** — every sensitive action (sending prices, confirming availability, booking visits) waits for a single tap
- **Voice replies** — AI answers with a warm professional voice; agents can pick from a library of stock voices (voice cloning available on the Pro tier)
- **Complete audit trail** — every AI action is logged and reversible

### For the client

- Immediate replies, even at 2am
- Curated property options, never spam
- One consistent voice, one consistent experience
- No "let me check and get back to you" — the AI actually checks

---

## Architecture
<div align="center">

# EstateFlow AI

**AI-powered operations & client handling system for real estate agents.**

Turns WhatsApp inquiries into qualified leads, matches them with verified properties,
books viewings, and keeps a human in control of every decision that matters.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)](https://react.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)](https://postgresql.org)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose)
[![License](https://img.shields.io/badge/license-Commercial-blue)](#license)

</div>

---

## Table of Contents

- [Why EstateFlow](#why-estateflow)
- [What It Does](#what-it-does)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Quickstart](#quickstart)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [API Reference](#api-reference)
- [Human-in-the-Loop Model](#human-in-the-loop-model)
- [Data Model](#data-model)
- [Deployment](#deployment)
- [Pricing & Tiers](#pricing--tiers)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Why EstateFlow

Solo real estate agents lose deals not because they're bad at closing — but because they can't answer 40 WhatsApp messages at 11pm. Every missed inquiry is a missed commission. Every forgotten follow-up is a client signed by a competitor.

EstateFlow AI is the digital teammate that answers every message, qualifies every lead, matches every property, and follows up relentlessly — while keeping the agent firmly in control of anything that touches money or reputation.

**The core bet:** AI should handle 90% of the work, and the human should approve the 10% that decides whether a deal closes.

---

## What It Does

### For the agent

- **24/7 AI receptionist** — replies to WhatsApp, Instagram, website, and phone inquiries within seconds
- **Automatic lead qualification** — extracts intent, budget, area, size, and preferences from natural conversation
- **Property matching engine** — ranks available listings by fit, not just price
- **Follow-up automation** — timed reminders, no client ever goes cold
- **Approval Center** — every sensitive action (sending prices, confirming availability, booking visits) waits for a single tap
- **Voice replies** — AI answers with a warm professional voice; agents can pick from a library of stock voices (voice cloning available on the Pro tier)
- **Complete audit trail** — every AI action is logged and reversible

### For the client

- Immediate replies, even at 2am
- Curated property options, never spam
- One consistent voice, one consistent experience
- No "let me check and get back to you" — the AI actually checks

---

## Architecture
┌──────────────────────────────────────────────────────────────────┐
│ CLIENT CHANNELS │
│ WhatsApp · Instagram · Website · Phone · Manual (demo) │
└──────────────────────────────┬───────────────────────────────────┘
│ webhook
▼
┌──────────────────────────────────────────────────────────────────┐
│ FASTAPI BACKEND │
│ │
│ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ │
│ │ AI │ │ Property │ │ Approval │ │
│ │ Orchestrator │→ │ Matcher │→ │ Service │ │
│ └──────────────┘ └──────────────┘ └──────────────┘ │
│ │ │ │
│ │ ┌────────────────────┘ │
│ ▼ ▼ │
│ ┌──────────────┐ ┌──────────────┐ │
│ │ Audit Log │ │ Human │ │
│ │ (immutable) │ │ Approves │ │
│ └──────────────┘ └──────────────┘ │
└──────────────────────────────┬───────────────────────────────────┘
│
▼
┌──────────────────────────────────────────────────────────────────┐
│ PostgreSQL 16 · Redis 7 │
│ Tenant-isolated, append-only audit, async workers │
└──────────────────────────────────────────────────────────────────┘

**Key architectural principles:**

1. **Multi-tenant by design.** Every table carries `tenant_id`. Every query is tenant-scoped. One customer's data never touches another's.
2. **Human-in-the-loop by default.** The AI *proposes*, the human *approves*, the system *executes*. Nothing that touches money ships without a tap.
3. **Auditable by construction.** Every AI action writes an `AuditLog` row. Every approval records who approved it, when, and with what edits.
4. **Never invents data.** The AI has hard-coded rules: it cannot claim a property is available unless the database confirms it. It cannot negotiate. It cannot promise a price.
5. **Fail-safe.** If a voice generation fails, the message falls back to text. If an LLM call times out, the user sees a graceful retry prompt, not an error.

---

## Tech Stack

| Layer | Technology | Why |
|---|---|---|
| **Backend framework** | FastAPI 0.115 (async) | Async-native, ~10× faster than Flask for I/O workloads, auto OpenAPI docs |
| **Database** | PostgreSQL 16 | ACID, JSON columns, row-level security, battle-tested |
| **ORM** | SQLAlchemy 2.0 (async) | Type-hint native, mature, async support is production-ready |
| **Cache / Queue** | Redis 7 | Session state, rate limiting, Celery broker |
| **Background jobs** | Celery 5.4 | Follow-up engine, voice generation polling, scheduled reminders |
| **Frontend** | React 18 + Vite 5 | Fast dev cycle, tiny bundles, industry standard |
| **Styling** | Tailwind CSS 3.4 | Utility-first, no runtime cost, custom warm-stone palette |
| **State** | Zustand 4.5 | 1KB alternative to Redux, perfect for auth + UI state |
| **LLM** | OpenAI `gpt-4o-mini` | Best cost/quality ratio (~$0.01 per conversation) |
| **TTS** | OpenAI `tts-1` (stock) / ElevenLabs (cloned) | Stock is $15/M chars; cloning on Pro tier |
| **Payments** | Stripe Billing | Industry standard, no PCI burden on us |
| **Infra** | Docker Compose (dev) / Fly.io or Railway (prod) | One-command dev parity, cheap prod deploys |

---

## Quickstart

### One-command dev environment

The backend runs at http://localhost:8000 · OpenAPI docs at http://localhost:8000/docs

In a second terminal:
bash

cd frontend
npm install
npm run dev

Frontend runs at http://localhost:5173.
Create your account
bash

curl -X POST http://localhost:8000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email": "you@example.com",
    "full_name": "Your Name",
    "password": "SecurePass123!",
    "business_name": "Your Realty"
  }'

Use these credentials to log in at http://localhost:5173.
Try the AI (60-second demo)

    Add 3 properties in Properties (mark each verified)

    Open AI Inbox and type:
    text

I need a 10 marla house in DHA Lahore under 3 crore

    Watch the AI qualify the lead, match properties, and create an Approval

    Click Approvals → Approve & execute

    The client receives curated property options

You just ran an end-to-end AI sales loop.
Verify it's healthy
bash

curl http://localhost:8000/health
# {"status":"ok"}

Configuration

All configuration lives in .env. Nothing is hard-coded.
Variable	Required	Purpose
OPENAI_API_KEY	✅	LLM + stock TTS. Get one at platform.openai.com
JWT_SECRET	✅	64-char random hex (openssl rand -hex 32)
POSTGRES_PASSWORD	✅	Database password — change from default
DATABASE_URL	auto	Set by docker-compose.yml — override only for external DB
REDIS_URL	auto	Set by docker-compose.yml
ELEVENLABS_API_KEY	⚙️ optional	Required only for voice cloning (Pro tier)
STRIPE_SECRET_KEY	⚙️ optional	Required only for billing. Leave empty for self-hosted use
STRIPE_WEBHOOK_SECRET	⚙️ optional	Required only for subscription management
FRONTEND_URL	auto	CORS origin. Change when deploying
Generating a JWT secret
bash

openssl rand -hex 32

Getting an OpenAI key

    https://platform.openai.com/api-keys → Create new secret key

    Add $5 credit at Billing (lasts ~500 test conversations)

Getting an ElevenLabs key (voice cloning only)

    https://elevenlabs.io → sign up → Profile → API Keys

    Starter plan ($22/mo) is required for Professional Voice Cloning

Project Structure
text

estateflow-ai/
├── backend/
│   ├── app/
│   │   ├── main.py                    # FastAPI app + router wiring
│   │   ├── core/
│   │   │   ├── config.py              # Pydantic settings, reads .env
│   │   │   ├── database.py            # Async engine + session
│   │   │   ├── security.py            # JWT, password hashing
│   │   │   ├── tenant.py              # Tenant context (contextvar)
│   │   │   └── logging.py             # Structlog JSON logs
│   │   ├── models/                    # SQLAlchemy 2.0 models
│   │   │   ├── tenant.py              # Multi-tenant root
│   │   │   ├── user.py                # Agent accounts
│   │   │   ├── lead.py                # Clients (buyers/renters/sellers)
│   │   │   ├── property.py            # Listings with verification flags
│   │   │   ├── conversation.py        # Channel-agnostic threads
│   │   │   ├── approval.py            # Human-in-the-loop queue
│   │   │   ├── appointment.py         # Viewings
│   │   │   ├── agent_task.py          # AI → human task assignments
│   │   │   ├── voice_consent.py       # Immutable consent record (Pro)
│   │   │   └── audit.py               # Append-only audit log
│   │   ├── schemas/                   # Pydantic request/response models
│   │   ├── api/v1/                    # HTTP routers, one per resource
│   │   │   ├── auth.py                # Signup, login
│   │   │   ├── leads.py
│   │   │   ├── properties.py
│   │   │   ├── conversations.py
│   │   │   ├── approvals.py
│   │   │   ├── agent_tasks.py
│   │   │   ├── voice.py               # Clone, preview, revoke
│   │   │   ├── tts.py                 # Stock voice picker
│   │   │   ├── analytics.py
│   │   │   ├── billing.py             # Stripe checkout
│   │   │   └── webhooks.py            # WhatsApp, Stripe
│   │   ├── services/                  # Business logic (pure, testable)
│   │   │   ├── ai_orchestrator.py     # ★ The brain
│   │   │   ├── property_matcher.py    # Ranking algorithm
│   │   │   ├── approval_service.py    # ★ Human-in-the-loop execution
│   │   │   ├── voice_service.py       # ElevenLabs cloning (Pro)
│   │   │   ├── tts_service.py         # OpenAI stock voices
│   │   │   ├── followup_engine.py     # Scheduled outreach
│   │   │   └── audit.py               # Central audit helper
│   │   └── workers/
│   │       ├── celery_app.py
│   │       └── tasks.py               # Cron: follow-ups, reminders
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx                    # Routing + auth gate
│   │   ├── index.css                  # Tailwind + design tokens
│   │   ├── lib/
│   │   │   ├── api.js                 # Axios instance, JWT injection
│   │   │   └── theme.js               # Design system constants
│   │   ├── store/
│   │   │   ├── auth.js                # Zustand auth store
│   │   │   └── ui.js                  # Toasts, modals
│   │   ├── components/
│   │   │   ├── Layout.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── Topbar.jsx
│   │   │   ├── StatCard.jsx
│   │   │   └── AIDot.jsx              # Marks AI-generated content
│   │   └── pages/
│   │       ├── Login.jsx
│   │       ├── Dashboard.jsx
│   │       ├── Leads.jsx
│   │       ├── LeadDetail.jsx
│   │       ├── Properties.jsx
│   │       ├── Inbox.jsx              # ★ Client simulator
│   │       ├── Approvals.jsx
│   │       ├── ApprovalDetail.jsx     # ★ Approve / reject / edit
│   │       ├── VoiceProfile.jsx       # Clone + preview
│   │       └── Settings.jsx
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── index.html
│
├── docker-compose.yml
├── .env.example
└── README.md

Files marked ★ are the crown jewels — the pieces that make the product defensible.
API Reference

Full interactive docs at http://localhost:8000/docs (Swagger UI) or http://localhost:8000/redoc.
Authentication
Method	Endpoint	Purpose
POST	/api/v1/auth/signup	Create tenant + owner account
POST	/api/v1/auth/login	Get JWT
Leads
Method	Endpoint	Purpose
GET	/api/v1/leads	List tenant's leads (filter by status)
POST	/api/v1/leads	Create lead manually
GET	/api/v1/leads/{id}	Lead detail
Properties
Method	Endpoint	Purpose
GET	/api/v1/properties	List all
POST	/api/v1/properties	Add listing
POST	/api/v1/properties/{id}/verify	Mark price + availability confirmed
Conversations
Method	Endpoint	Purpose
POST	/api/v1/conversations/inbound	Simulate inbound message (or wired to WhatsApp webhook)
GET	/api/v1/conversations/{id}/messages	Full thread
Approvals (human-in-the-loop)
Method	Endpoint	Purpose
GET	/api/v1/approvals	Pending queue
POST	/api/v1/approvals/{id}/approve	Approve + execute
POST	/api/v1/approvals/{id}/reject	Reject with note
Voice
Method	Endpoint	Purpose
GET	/api/v1/tts/voices	Stock voice library
POST	/api/v1/tts/select	Pick a voice
POST	/api/v1/tts/preview	Preview before selecting
GET	/api/v1/voice/consent-text	Consent disclosure (Pro)
POST	/api/v1/voice/consent	Sign consent
POST	/api/v1/voice/clone	Upload samples + clone
DELETE	/api/v1/voice/revoke	Revoke + delete model
Analytics
Method	Endpoint	Purpose
GET	/api/v1/analytics/overview	Dashboard stats
Billing
Method	Endpoint	Purpose
POST	/api/v1/billing/checkout	Stripe checkout session
Webhooks
Method	Endpoint	Purpose
POST	/api/v1/webhooks/whatsapp	Meta Cloud API inbound
POST	/api/v1/webhooks/stripe	Subscription lifecycle
Human-in-the-Loop Model

The single most important design decision in this codebase.

Every action the AI wants to take falls into one of three buckets:
Action	Autonomy
Reply with a follow-up question	Full — AI just sends it
Send property matches to a client	Approval required — creates an Approval row
Confirm price / availability	Verification required — creates an AgentTask
Book a viewing	Approval required
Send a negotiation offer	Approval required
Close a deal	Human-only

The ApprovalService is the gatekeeper. It stores the AI's proposed_payload, waits for approved_by_id + final_payload, then executes. Every execution writes to AuditLog.

Why this matters commercially: buyers of B2B software (especially real estate brokers) don't trust "fully autonomous AI" yet. They trust "AI that does 90% and asks me before the 10% that matters." That's what you're selling.
Data Model

Core entities and their relationships:
text

Tenant ─┬─ Users (agents, owners)
        ├─ Leads ──┬─ Conversations ── Messages
        │          ├─ Approvals
        │          ├─ Appointments
        │          └─ AgentTasks
        ├─ Properties ── Appointments
        ├─ Approvals
        ├─ AgentTasks
        ├─ VoiceConsents
        └─ AuditLogs (immutable)

Every business table carries:

    id (UUID v4)

    tenant_id (FK to tenants — enforces isolation)

    created_at / updated_at (UTC timestamps)

AuditLog is append-only — rows are never UPDATEd or DELETEd. This is the compliance foundation.
Deployment
Recommended: Fly.io
bash

# Backend
cd backend
fly launch
fly postgres create --name estateflow-db
fly postgres attach estateflow-db
fly secrets set OPENAI_API_KEY=sk-... JWT_SECRET=...
fly deploy

# Frontend
cd frontend
fly launch --name estateflow-web
fly deploy

Cost: ~$10–15/mo for the backend (shared-cpu-1x, 512MB), Postgres $5/mo minimum.
Alternative: Railway

    New project → import GitHub repo

    Add Postgres + Redis plugins

    Set env vars in dashboard

    Deploy — Railway auto-detects Dockerfile

Cost: ~$5–20/mo depending on traffic.
Production checklist

Before your first paying customer:

    □

    JWT_SECRET is 64 random chars, not the default
    □

    POSTGRES_PASSWORD is strong, not postgres
    □

    ENV=production, DEBUG=false
    □

    HTTPS only (Fly/Railway do this by default)
    □

    Database backups enabled (Fly Postgres does this; verify)
    □

    Stripe webhook secret set + webhook endpoint registered
    □

    WhatsApp webhook signature verification enabled (see webhooks.py)
    □

    Rate limiting on /auth/* and /webhooks/* (add slowapi)
    □

    Alembic migrations set up (replace create_all on startup)
    □

    Sentry or equivalent error tracking
    □

    Daily DB backup verified by test restore

Pricing & Tiers
Tier	Price	Includes
Trial	Free · 14 days	Full product, 100 AI replies, stock voice only
Pro	$79 / month	Unlimited leads, unlimited AI replies, voice cloning, priority support
Enterprise	Contact	Multi-agent teams, custom LLM, dedicated onboarding

Stripe handles proration, failed-payment retries, and invoicing. Subscription state syncs via the /webhooks/stripe handler.
Roadmap
Q1 — Foundation (shipped)

    ✅ Multi-tenant auth

    ✅ AI client receptionist (WhatsApp/website)

    ✅ Property matching engine

    ✅ Approval Center

    ✅ Stock voice replies

    ✅ Audit trail

Q2 — Automation depth

    ⏳ Celery follow-up engine (scheduled outreach)

    ⏳ Appointment reminders + confirmations

    ⏳ Agent task dashboard (AI-created to-dos)

    ⏳ WhatsApp Cloud API outbound (not just webhook in)

    ⏳ Voice cloning (Professional Voice Clone via ElevenLabs)

Q3 — Intelligence

    ⏳ Property photo AI (detect issues, suggest pricing)

    ⏳ Comparable-sales analysis

    ⏳ Negotiation assistant (with strict approval gates)

    ⏳ Voice notes from client → structured extraction (Whisper)

    ⏳ Phone-call AI receptionist (Twilio + OpenAI Realtime)

Q4 — Scale

    ⏳ Multi-agent teams (per-tenant user management)

    ⏳ Custom AI tone training per agency

    ⏳ API for third-party integrations

    ⏳ White-label option

Contributing

This is a commercial product — contributions are by invitation only during closed beta. For partnership or OEM inquiries: founders@estateflow.ai

If you're self-hosting and want to contribute fixes back:

    Fork the repo

    Create a feature branch (git checkout -b feature/amazing-thing)

    Write tests for the change

    Open a pull request with a description of why, not just what

Code style

    Backend: ruff check . + black . before committing

    Frontend: npm run lint (ESLint + Prettier)

    Commit messages: Conventional Commits (feat:, fix:, chore:)

License

Proprietary — All Rights Reserved.

Copyright © 2024–2025 EstateFlow AI.

This software is provided for evaluation and self-hosted personal use. Commercial redistribution, resale, or SaaS hosting for third parties requires a written license agreement. Contact founders@estateflow.ai for licensing terms.
<div align="center">

Built with the belief that AI should amplify humans, not replace them.

Website · Docs · Twitter
</div> ```
Where to Save It

Save the whole thing as README.md in the project root (same folder as docker-compose.yml). GitHub renders it automatically when someone opens the repo.
One Last Tip: Ship the Screenshot Version

After you run it and take 3 screenshots (Dashboard, AI Inbox mid-conversation, Approval Center with a pending item), add them to the README right under the title:
markdown

<div align="center">
  <img src="./docs/dashboard.png" alt="Dashboard" width="800"/>
  <img src="./docs/inbox.png" alt="AI Inbox" width="800"/>
  <img src="./docs/approval.png" alt="Approval Center" width="800"/>
</div>

Screenshots in a README are worth 100× more than bullet points when a prospect opens your repo to decide whether to buy. Take them after you run Step 7 of the demo. That's your first sales asset.

The backend runs at http://localhost:8000 · OpenAPI docs at http://localhost:8000/docs

In a second terminal:
bash

cd frontend
npm install
npm run dev

Frontend runs at http://localhost:5173.
Create your account
bash

curl -X POST http://localhost:8000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email": "you@example.com",
    "full_name": "Your Name",
    "password": "SecurePass123!",
    "business_name": "Your Realty"
  }'

Use these credentials to log in at http://localhost:5173.
Try the AI (60-second demo)

    Add 3 properties in Properties (mark each verified)

    Open AI Inbox and type:
    text

I need a 10 marla house in DHA Lahore under 3 crore

    Watch the AI qualify the lead, match properties, and create an Approval

    Click Approvals → Approve & execute

    The client receives curated property options

You just ran an end-to-end AI sales loop.
Verify it's healthy
bash

curl http://localhost:8000/health
# {"status":"ok"}

Configuration

All configuration lives in .env. Nothing is hard-coded.
Variable	Required	Purpose
OPENAI_API_KEY	✅	LLM + stock TTS. Get one at platform.openai.com
JWT_SECRET	✅	64-char random hex (openssl rand -hex 32)
POSTGRES_PASSWORD	✅	Database password — change from default
DATABASE_URL	auto	Set by docker-compose.yml — override only for external DB
REDIS_URL	auto	Set by docker-compose.yml
ELEVENLABS_API_KEY	⚙️ optional	Required only for voice cloning (Pro tier)
STRIPE_SECRET_KEY	⚙️ optional	Required only for billing. Leave empty for self-hosted use
STRIPE_WEBHOOK_SECRET	⚙️ optional	Required only for subscription management
FRONTEND_URL	auto	CORS origin. Change when deploying
Generating a JWT secret
bash

openssl rand -hex 32

Getting an OpenAI key

    https://platform.openai.com/api-keys → Create new secret key

    Add $5 credit at Billing (lasts ~500 test conversations)

Getting an ElevenLabs key (voice cloning only)

    https://elevenlabs.io → sign up → Profile → API Keys

    Starter plan ($22/mo) is required for Professional Voice Cloning

Project Structure
text

estateflow-ai/
├── backend/
│   ├── app/
│   │   ├── main.py                    # FastAPI app + router wiring
│   │   ├── core/
│   │   │   ├── config.py              # Pydantic settings, reads .env
│   │   │   ├── database.py            # Async engine + session
│   │   │   ├── security.py            # JWT, password hashing
│   │   │   ├── tenant.py              # Tenant context (contextvar)
│   │   │   └── logging.py             # Structlog JSON logs
│   │   ├── models/                    # SQLAlchemy 2.0 models
│   │   │   ├── tenant.py              # Multi-tenant root
│   │   │   ├── user.py                # Agent accounts
│   │   │   ├── lead.py                # Clients (buyers/renters/sellers)
│   │   │   ├── property.py            # Listings with verification flags
│   │   │   ├── conversation.py        # Channel-agnostic threads
│   │   │   ├── approval.py            # Human-in-the-loop queue
│   │   │   ├── appointment.py         # Viewings
│   │   │   ├── agent_task.py          # AI → human task assignments
│   │   │   ├── voice_consent.py       # Immutable consent record (Pro)
│   │   │   └── audit.py               # Append-only audit log
│   │   ├── schemas/                   # Pydantic request/response models
│   │   ├── api/v1/                    # HTTP routers, one per resource
│   │   │   ├── auth.py                # Signup, login
│   │   │   ├── leads.py
│   │   │   ├── properties.py
│   │   │   ├── conversations.py
│   │   │   ├── approvals.py
│   │   │   ├── agent_tasks.py
│   │   │   ├── voice.py               # Clone, preview, revoke
│   │   │   ├── tts.py                 # Stock voice picker
│   │   │   ├── analytics.py
│   │   │   ├── billing.py             # Stripe checkout
│   │   │   └── webhooks.py            # WhatsApp, Stripe
│   │   ├── services/                  # Business logic (pure, testable)
│   │   │   ├── ai_orchestrator.py     # ★ The brain
│   │   │   ├── property_matcher.py    # Ranking algorithm
│   │   │   ├── approval_service.py    # ★ Human-in-the-loop execution
│   │   │   ├── voice_service.py       # ElevenLabs cloning (Pro)
│   │   │   ├── tts_service.py         # OpenAI stock voices
│   │   │   ├── followup_engine.py     # Scheduled outreach
│   │   │   └── audit.py               # Central audit helper
│   │   └── workers/
│   │       ├── celery_app.py
│   │       └── tasks.py               # Cron: follow-ups, reminders
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx                    # Routing + auth gate
│   │   ├── index.css                  # Tailwind + design tokens
│   │   ├── lib/
│   │   │   ├── api.js                 # Axios instance, JWT injection
│   │   │   └── theme.js               # Design system constants
│   │   ├── store/
│   │   │   ├── auth.js                # Zustand auth store
│   │   │   └── ui.js                  # Toasts, modals
│   │   ├── components/
│   │   │   ├── Layout.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── Topbar.jsx
│   │   │   ├── StatCard.jsx
│   │   │   └── AIDot.jsx              # Marks AI-generated content
│   │   └── pages/
│   │       ├── Login.jsx
│   │       ├── Dashboard.jsx
│   │       ├── Leads.jsx
│   │       ├── LeadDetail.jsx
│   │       ├── Properties.jsx
│   │       ├── Inbox.jsx              # ★ Client simulator
│   │       ├── Approvals.jsx
│   │       ├── ApprovalDetail.jsx     # ★ Approve / reject / edit
│   │       ├── VoiceProfile.jsx       # Clone + preview
│   │       └── Settings.jsx
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── index.html
│
├── docker-compose.yml
├── .env.example
└── README.md

Files marked ★ are the crown jewels — the pieces that make the product defensible.
API Reference

Full interactive docs at http://localhost:8000/docs (Swagger UI) or http://localhost:8000/redoc.
Authentication
Method	Endpoint	Purpose
POST	/api/v1/auth/signup	Create tenant + owner account
POST	/api/v1/auth/login	Get JWT
Leads
Method	Endpoint	Purpose
GET	/api/v1/leads	List tenant's leads (filter by status)
POST	/api/v1/leads	Create lead manually
GET	/api/v1/leads/{id}	Lead detail
Properties
Method	Endpoint	Purpose
GET	/api/v1/properties	List all
POST	/api/v1/properties	Add listing
POST	/api/v1/properties/{id}/verify	Mark price + availability confirmed
Conversations
Method	Endpoint	Purpose
POST	/api/v1/conversations/inbound	Simulate inbound message (or wired to WhatsApp webhook)
GET	/api/v1/conversations/{id}/messages	Full thread
Approvals (human-in-the-loop)
Method	Endpoint	Purpose
GET	/api/v1/approvals	Pending queue
POST	/api/v1/approvals/{id}/approve	Approve + execute
POST	/api/v1/approvals/{id}/reject	Reject with note
Voice
Method	Endpoint	Purpose
GET	/api/v1/tts/voices	Stock voice library
POST	/api/v1/tts/select	Pick a voice
POST	/api/v1/tts/preview	Preview before selecting
GET	/api/v1/voice/consent-text	Consent disclosure (Pro)
POST	/api/v1/voice/consent	Sign consent
POST	/api/v1/voice/clone	Upload samples + clone
DELETE	/api/v1/voice/revoke	Revoke + delete model
Analytics
Method	Endpoint	Purpose
GET	/api/v1/analytics/overview	Dashboard stats
Billing
Method	Endpoint	Purpose
POST	/api/v1/billing/checkout	Stripe checkout session
Webhooks
Method	Endpoint	Purpose
POST	/api/v1/webhooks/whatsapp	Meta Cloud API inbound
POST	/api/v1/webhooks/stripe	Subscription lifecycle
Human-in-the-Loop Model

The single most important design decision in this codebase.

Every action the AI wants to take falls into one of three buckets:
Action	Autonomy
Reply with a follow-up question	Full — AI just sends it
Send property matches to a client	Approval required — creates an Approval row
Confirm price / availability	Verification required — creates an AgentTask
Book a viewing	Approval required
Send a negotiation offer	Approval required
Close a deal	Human-only

The ApprovalService is the gatekeeper. It stores the AI's proposed_payload, waits for approved_by_id + final_payload, then executes. Every execution writes to AuditLog.

Why this matters commercially: buyers of B2B software (especially real estate brokers) don't trust "fully autonomous AI" yet. They trust "AI that does 90% and asks me before the 10% that matters." That's what you're selling.
Data Model

Core entities and their relationships:
text

Tenant ─┬─ Users (agents, owners)
        ├─ Leads ──┬─ Conversations ── Messages
        │          ├─ Approvals
        │          ├─ Appointments
        │          └─ AgentTasks
        ├─ Properties ── Appointments
        ├─ Approvals
        ├─ AgentTasks
        ├─ VoiceConsents
        └─ AuditLogs (immutable)

Every business table carries:

    id (UUID v4)

    tenant_id (FK to tenants — enforces isolation)

    created_at / updated_at (UTC timestamps)

AuditLog is append-only — rows are never UPDATEd or DELETEd. This is the compliance foundation.
Deployment
Recommended: Fly.io
bash

# Backend
cd backend
fly launch
fly postgres create --name estateflow-db
fly postgres attach estateflow-db
fly secrets set OPENAI_API_KEY=sk-... JWT_SECRET=...
fly deploy

# Frontend
cd frontend
fly launch --name estateflow-web
fly deploy

Cost: ~$10–15/mo for the backend (shared-cpu-1x, 512MB), Postgres $5/mo minimum.
Alternative: Railway

    New project → import GitHub repo

    Add Postgres + Redis plugins

    Set env vars in dashboard

    Deploy — Railway auto-detects Dockerfile

Cost: ~$5–20/mo depending on traffic.
Production checklist

Before your first paying customer:

    □

    JWT_SECRET is 64 random chars, not the default
    □

    POSTGRES_PASSWORD is strong, not postgres
    □

    ENV=production, DEBUG=false
    □

    HTTPS only (Fly/Railway do this by default)
    □

    Database backups enabled (Fly Postgres does this; verify)
    □

    Stripe webhook secret set + webhook endpoint registered
    □

    WhatsApp webhook signature verification enabled (see webhooks.py)
    □

    Rate limiting on /auth/* and /webhooks/* (add slowapi)
    □

    Alembic migrations set up (replace create_all on startup)
    □

    Sentry or equivalent error tracking
    □

    Daily DB backup verified by test restore

Pricing & Tiers
Tier	Price	Includes
Trial	Free · 14 days	Full product, 100 AI replies, stock voice only
Pro	$79 / month	Unlimited leads, unlimited AI replies, voice cloning, priority support
Enterprise	Contact	Multi-agent teams, custom LLM, dedicated onboarding

Stripe handles proration, failed-payment retries, and invoicing. Subscription state syncs via the /webhooks/stripe handler.
Roadmap
Q1 — Foundation (shipped)

    ✅ Multi-tenant auth

    ✅ AI client receptionist (WhatsApp/website)

    ✅ Property matching engine

    ✅ Approval Center

    ✅ Stock voice replies

    ✅ Audit trail

Q2 — Automation depth

    ⏳ Celery follow-up engine (scheduled outreach)

    ⏳ Appointment reminders + confirmations

    ⏳ Agent task dashboard (AI-created to-dos)

    ⏳ WhatsApp Cloud API outbound (not just webhook in)

    ⏳ Voice cloning (Professional Voice Clone via ElevenLabs)

Q3 — Intelligence

    ⏳ Property photo AI (detect issues, suggest pricing)

    ⏳ Comparable-sales analysis

    ⏳ Negotiation assistant (with strict approval gates)

    ⏳ Voice notes from client → structured extraction (Whisper)

    ⏳ Phone-call AI receptionist (Twilio + OpenAI Realtime)

Q4 — Scale

    ⏳ Multi-agent teams (per-tenant user management)

    ⏳ Custom AI tone training per agency

    ⏳ API for third-party integrations

    ⏳ White-label option

Contributing

This is a commercial product — contributions are by invitation only during closed beta. For partnership or OEM inquiries: founders@estateflow.ai

If you're self-hosting and want to contribute fixes back:

    Fork the repo

    Create a feature branch (git checkout -b feature/amazing-thing)

    Write tests for the change

    Open a pull request with a description of why, not just what

Code style

    Backend: ruff check . + black . before committing

    Frontend: npm run lint (ESLint + Prettier)

    Commit messages: Conventional Commits (feat:, fix:, chore:)

License

Proprietary — All Rights Reserved.

Copyright © 2024–2025 EstateFlow AI.

This software is provided for evaluation and self-hosted personal use. Commercial redistribution, resale, or SaaS hosting for third parties requires a written license agreement. Contact founders@estateflow.ai for licensing terms.
<div align="center">

