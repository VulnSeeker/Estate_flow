 <div align="center">

# EstateFlow AI

**AI-powered operations & client handling system for real estate agents.**

Turns WhatsApp inquiries into qualified leads, matches them with verified properties, books viewings, and keeps a human in control of every decision that matters.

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

Solo real estate agents lose deals not because they're bad at closing — but because they can't answer 40 WhatsApp messages at 11 PM.

Every missed inquiry is a missed commission. Every forgotten follow-up is a client signed by a competitor.

EstateFlow AI is the digital teammate that answers every message, qualifies every lead, matches every property, and follows up — while keeping the agent firmly in control of anything that affects money or reputation.

**The core bet:** AI should handle 90% of the work, and the human should approve the 10% that decides whether a deal closes.

---

## What It Does

### For the Agent

- **24/7 AI receptionist** — Replies to WhatsApp, Instagram, website, and phone inquiries.
- **Automatic lead qualification** — Extracts intent, budget, area, size, and preferences from natural conversations.
- **Property matching engine** — Ranks available listings by suitability, not just price.
- **Follow-up automation** — Schedules reminders so potential clients don't go cold.
- **Approval Center** — Sensitive actions, including sending property prices, confirming availability, and booking visits, require human approval.
- **Voice replies** — AI can respond using a warm, professional voice. Agents can choose from stock voices, with voice cloning planned for the Pro tier.
- **Complete audit trail** — Records AI actions and approval decisions.

### For the Client

- Immediate replies, even outside business hours.
- Curated property options instead of spam.
- One consistent voice and experience.
- Verified property information rather than unsupported promises.

---

## Architecture

```mermaid
flowchart TB
    A["Client Channels<br/>WhatsApp · Instagram · Website · Phone · Manual Demo"]
    B["FastAPI Backend"]
    C["AI Orchestrator"]
    D["Property Matcher"]
    E["Approval Service"]
    F["Audit Log<br/>Append-only"]
    G["Human Approval"]
    H[("PostgreSQL 16")]
    I[("Redis 7")]

    A -->|Webhook / Message| B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    G -->|Approved action| B
    B --> H
    B --> I
```

### Key Architectural Principles

1. **Multi-tenant by design.** Every business record is associated with a tenant. Queries must be tenant-scoped so one customer's data cannot be accessed by another.

2. **Human-in-the-loop by default.** The AI proposes, the human approves, and the system executes. Sensitive actions require human approval.

3. **Auditable by construction.** Every AI action writes an `AuditLog` record. Approval records include who approved the action, when it happened, and any edits made.

4. **Never invents data.** The AI must not claim a property is available unless the database confirms it. It cannot independently negotiate or promise a price.

5. **Fail-safe behavior.** If voice generation fails, the system can fall back to text. If an LLM request times out, the user should receive a graceful retry prompt rather than an unhandled error.

---

## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Backend framework | FastAPI 0.115 | Async API and automatic OpenAPI documentation |
| Database | PostgreSQL 16 | Persistent relational data, JSON columns, and row-level security support |
| ORM | SQLAlchemy 2.0 (async) | Database models and asynchronous queries |
| Cache / Queue | Redis 7 | Session state, rate limiting, and Celery broker |
| Background jobs | Celery 5.4 | Follow-ups, voice generation polling, and scheduled reminders |
| Frontend | React 18 + Vite 5 | User interface and development tooling |
| Styling | Tailwind CSS 3.4 | Utility-first styling and custom design system |
| State management | Zustand 4.5 | Authentication and UI state |
| LLM | OpenAI `gpt-4o-mini` | Lead qualification and conversational AI |
| Text-to-speech | OpenAI `tts-1` / ElevenLabs | Stock voice generation and planned voice cloning |
| Payments | Stripe Billing | Subscription management |
| Infrastructure | Docker Compose / Fly.io / Railway | Development and deployment |

---

## Quickstart

### Prerequisites

- Docker and Docker Compose
- Node.js and npm
- An OpenAI API key

### 1. Clone the repository

```bash
git clone https://github.com/OWNER/estateflow-ai.git
cd estateflow-ai
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Update the values in `.env`, especially your OpenAI API key and security secrets.

### 3. Start the backend services

```bash
docker compose up --build
```

The backend is expected to run at:

- API: http://localhost:8000
- Swagger documentation: http://localhost:8000/docs
- ReDoc documentation: http://localhost:8000/redoc

### 4. Start the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend runs at:

http://localhost:5173

### 5. Create your account

```bash
curl -X POST http://localhost:8000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email": "you@example.com",
    "full_name": "Your Name",
    "password": "SecurePass123!",
    "business_name": "Your Realty"
  }'
```

Use your account credentials to log in through the frontend.

### 6. Try the AI — 60-second demo

1. Add three properties in the Properties section.
2. Mark each property as verified.
3. Open the AI Inbox.
4. Enter this example inquiry:

```text
I need a 10 marla house in DHA Lahore under 3 crore.
```

5. Watch the AI qualify the lead, match suitable properties, and create an approval request.
6. Open Approvals.
7. Review the suggested property matches.
8. Click **Approve & Execute**.

You have now tested the main AI-assisted sales workflow.

### 7. Verify the backend

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "ok"
}
```

---

## Configuration

All configuration lives in `.env`.

| Variable | Required | Purpose |
|---|---|---|
| `OPENAI_API_KEY` | Yes | LLM and stock text-to-speech |
| `JWT_SECRET` | Yes | JWT signing secret |
| `POSTGRES_PASSWORD` | Yes | Database password |
| `DATABASE_URL` | Automatic | Database connection configured by Docker Compose |
| `REDIS_URL` | Automatic | Redis connection configured by Docker Compose |
| `ELEVENLABS_API_KEY` | Optional | Voice cloning integration |
| `STRIPE_SECRET_KEY` | Optional | Stripe billing integration |
| `STRIPE_WEBHOOK_SECRET` | Optional | Stripe webhook verification |
| `FRONTEND_URL` | Automatic | Frontend CORS origin |

### Generate a JWT Secret

```bash
openssl rand -hex 32
```

Use the generated value as `JWT_SECRET`.

### Get an OpenAI API Key

1. Visit https://platform.openai.com/api-keys
2. Create a new secret key.
3. Add the key to your `.env` file.

### Get an ElevenLabs API Key

1. Visit https://elevenlabs.io
2. Create an account.
3. Open your profile and navigate to API Keys.
4. Configure the key if you plan to use the voice cloning integration.

---

## Project Structure

```text
estateflow-ai/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   ├── security.py
│   │   │   ├── tenant.py
│   │   │   └── logging.py
│   │   │
│   │   ├── models/
│   │   │   ├── tenant.py
│   │   │   ├── user.py
│   │   │   ├── lead.py
│   │   │   ├── property.py
│   │   │   ├── conversation.py
│   │   │   ├── approval.py
│   │   │   ├── appointment.py
│   │   │   ├── agent_task.py
│   │   │   ├── voice_consent.py
│   │   │   └── audit.py
│   │   │
│   │   ├── schemas/
│   │   │
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── auth.py
│   │   │       ├── leads.py
│   │   │       ├── properties.py
│   │   │       ├── conversations.py
│   │   │       ├── approvals.py
│   │   │       ├── agent_tasks.py
│   │   │       ├── voice.py
│   │   │       ├── tts.py
│   │   │       ├── analytics.py
│   │   │       ├── billing.py
│   │   │       └── webhooks.py
│   │   │
│   │   ├── services/
│   │   │   ├── ai_orchestrator.py
│   │   │   ├── property_matcher.py
│   │   │   ├── approval_service.py
│   │   │   ├── voice_service.py
│   │   │   ├── tts_service.py
│   │   │   ├── followup_engine.py
│   │   │   └── audit.py
│   │   │
│   │   └── workers/
│   │       ├── celery_app.py
│   │       └── tasks.py
│   │
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx
│   │   ├── index.css
│   │   │
│   │   ├── lib/
│   │   │   ├── api.js
│   │   │   └── theme.js
│   │   │
│   │   ├── store/
│   │   │   ├── auth.js
│   │   │   └── ui.js
│   │   │
│   │   ├── components/
│   │   │   ├── Layout.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── Topbar.jsx
│   │   │   ├── StatCard.jsx
│   │   │   └── AIDot.jsx
│   │   │
│   │   └── pages/
│   │       ├── Login.jsx
│   │       ├── Dashboard.jsx
│   │       ├── Leads.jsx
│   │       ├── LeadDetail.jsx
│   │       ├── Properties.jsx
│   │       ├── Inbox.jsx
│   │       ├── Approvals.jsx
│   │       ├── ApprovalDetail.jsx
│   │       ├── VoiceProfile.jsx
│   │       └── Settings.jsx
│   │
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── index.html
│
├── docker-compose.yml
├── .env.example
└── README.md
```

**Core product components:**

- `ai_orchestrator.py` — Coordinates AI-driven client interactions.
- `property_matcher.py` — Ranks properties based on client requirements.
- `approval_service.py` — Controls human approval and execution.
- `audit.py` — Records important system actions.

---

## API Reference

Interactive API documentation is available through:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/auth/signup` | Create tenant and owner account |
| POST | `/api/v1/auth/login` | Authenticate and receive JWT |

### Leads

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/leads` | List tenant leads |
| POST | `/api/v1/leads` | Create a lead manually |
| GET | `/api/v1/leads/{id}` | Get lead details |

### Properties

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/properties` | List properties |
| POST | `/api/v1/properties` | Add a property listing |
| POST | `/api/v1/properties/{id}/verify` | Verify price and availability |

### Conversations

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/conversations/inbound` | Simulate an inbound message or receive a wired channel message |
| GET | `/api/v1/conversations/{id}/messages` | Retrieve conversation messages |

### Approvals

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/approvals` | List pending approvals |
| POST | `/api/v1/approvals/{id}/approve` | Approve and execute an action |
| POST | `/api/v1/approvals/{id}/reject` | Reject an action with a note |

### Voice

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/tts/voices` | List stock voices |
| POST | `/api/v1/tts/select` | Select a voice |
| POST | `/api/v1/tts/preview` | Preview a voice |
| GET | `/api/v1/voice/consent-text` | Retrieve voice consent disclosure |
| POST | `/api/v1/voice/consent` | Record voice consent |
| POST | `/api/v1/voice/clone` | Submit samples for voice cloning |
| DELETE | `/api/v1/voice/revoke` | Revoke consent and request model deletion |

### Analytics

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/analytics/overview` | Retrieve dashboard statistics |

### Billing

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/billing/checkout` | Create a Stripe checkout session |

### Webhooks

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/webhooks/whatsapp` | Receive Meta Cloud API messages |
| POST | `/api/v1/webhooks/stripe` | Handle subscription lifecycle events |

---

## Human-in-the-Loop Model

This is one of the most important design decisions in EstateFlow AI.

Every action the AI wants to take belongs to one of three categories:

| Action | Autonomy |
|---|---|
| Reply with a follow-up question | AI can execute |
| Send property matches to a client | Human approval required |
| Confirm property price or availability | Verification required |
| Book a viewing | Human approval required |
| Send a negotiation offer | Human approval required |
| Close a deal | Human-only |

### How Approval Works

The `ApprovalService` acts as the gatekeeper.

1. The AI creates a proposed action.
2. The system stores the proposed payload in an `Approval` record.
3. The agent reviews the proposed action.
4. The agent approves, rejects, or edits the payload.
5. The system executes the approved action.
6. The execution is recorded in the audit log.

This approach makes EstateFlow AI a human-supervised operations system rather than an uncontrolled autonomous agent.

---

## Data Model

Core entities and their relationships:

```mermaid
erDiagram
    Tenant ||--o{ User : has
    Tenant ||--o{ Lead : owns
    Tenant ||--o{ Property : lists
    Tenant ||--o{ Approval : receives
    Tenant ||--o{ AgentTask : assigns
    Tenant ||--o{ VoiceConsent : records
    Tenant ||--o{ AuditLog : stores

    Lead ||--o{ Conversation : has
    Conversation ||--o{ Message : contains
    Lead ||--o{ Approval : generates
    Lead ||--o{ Appointment : books
    Property ||--o{ Appointment : relates_to
```

### Common Business Fields

Every business table should include:

- `id` — UUID primary key.
- `tenant_id` — Foreign key to the tenant.
- `created_at` — Creation timestamp.
- `updated_at` — Last update timestamp.

### Audit Log

`AuditLog` is designed to be append-only. Existing audit records should not be updated or deleted through normal application operations.

This provides a foundation for tracking AI actions, human approvals, and important business decisions.

---

## Deployment

### Recommended: Fly.io

Example deployment workflow:

```bash
# Backend
cd backend
fly launch

fly postgres create --name estateflow-db
fly postgres attach estateflow-db

fly secrets set OPENAI_API_KEY=your-key JWT_SECRET=your-secret

fly deploy
```

Deploy the frontend separately:

```bash
cd frontend
fly launch --name estateflow-web
fly deploy
```

Deployment commands and resource requirements should be adjusted to match the actual Fly.io application configuration.

### Alternative: Railway

1. Create a new Railway project.
2. Import the GitHub repository.
3. Add PostgreSQL and Redis services.
4. Configure the required environment variables.
5. Configure and deploy the backend and frontend services.

### Production Checklist

Before accepting paying customers, verify the following:

- [ ] `JWT_SECRET` uses a strong, randomly generated secret.
- [ ] `POSTGRES_PASSWORD` is strong and not the default.
- [ ] `ENV=production` and `DEBUG=false`.
- [ ] HTTPS is enabled.
- [ ] Database backups are enabled.
- [ ] Stripe webhook secret is configured.
- [ ] WhatsApp webhook signature verification is enabled.
- [ ] Rate limiting is enabled on authentication and webhook endpoints.
- [ ] Alembic migrations are configured instead of relying on startup `create_all`.
- [ ] Error tracking is configured through Sentry or an equivalent service.
- [ ] Database backups have been tested through a restore procedure.
- [ ] Tenant isolation has been tested across all business endpoints.
- [ ] Approval and audit workflows have automated tests.

---

## Pricing & Tiers

| Tier | Price | Includes |
|---|---|---|
| Trial | Free for 14 days | Full product, 100 AI replies, stock voice only |
| Pro | $79/month | Unlimited leads, unlimited AI replies, voice cloning, priority support |
| Enterprise | Contact for pricing | Multi-agent teams, custom LLM, dedicated onboarding |

Stripe Billing is intended to handle subscription management, proration, failed-payment retries, and invoicing.

Subscription state is synchronized through the Stripe webhook integration.

*Pricing and feature availability are subject to change.*

---

## Roadmap

### Q1 — Foundation

- [x] Multi-tenant authentication
- [x] AI client receptionist foundation
- [x] Property matching engine
- [x] Approval Center
- [x] Stock voice replies
- [x] Audit trail

### Q2 — Automation Depth

- [ ] Celery follow-up engine
- [ ] Appointment reminders and confirmations
- [ ] Agent task dashboard
- [ ] WhatsApp Cloud API outbound messaging
- [ ] Voice cloning through ElevenLabs

### Q3 — Intelligence

- [ ] Property photo AI for detecting issues and suggesting pricing
- [ ] Comparable-sales analysis
- [ ] Negotiation assistant with strict approval gates
- [ ] Voice-note extraction using Whisper
- [ ] Phone-call AI receptionist using Twilio and OpenAI Realtime

### Q4 — Scale

- [ ] Multi-agent teams and per-tenant user management
- [ ] Custom AI tone configuration per agency
- [ ] Third-party integration API
- [ ] White-label option

---

## Contributing

EstateFlow AI is a commercial product. Contributions are by invitation during the closed beta.

For partnership or OEM inquiries:

**founders@estateflow.ai**

For self-hosted fixes and improvements:

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature/amazing-thing
```

3. Write tests for your changes.
4. Open a pull request explaining why the change is needed and what it improves.

### Code Style

| Area | Standard |
|---|---|
| Backend | Ruff and Black |
| Frontend | ESLint and Prettier |
| Commit messages | Conventional Commits |

Example commit messages:

```text
feat: add property matching filters
fix: prevent duplicate lead creation
chore: update dependencies
```

---

## License

**Proprietary — All Rights Reserved.**

Copyright © 2024–2025 EstateFlow AI.

This software is provided for evaluation and self-hosted personal use. Commercial redistribution, resale, or SaaS hosting for third parties requires a written license agreement.

For licensing terms, contact:

**founders@estateflow.ai**

---

<div align="center">

Built with the belief that AI should amplify humans, not replace them.

Website · Docs · Twitter

</div>
