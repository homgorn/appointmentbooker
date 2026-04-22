# SMB Agent Hub — Technical Architecture

## Overview

**Stack:** Next.js (Frontend) + Fastify (API) + Python Workers + PostgreSQL + Redis

---

## 1. System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         CLIENTS                                │
│  ┌─────────┐  ┌────────────┐  ┌─────────┐  ┌────────┐  │
│  │  Web   │  │ Dashboard │  │ Mobile  │  │  CLI   │  │
│  └────┬────┘  └─────┬──────┘  └────┬────┘  └───┬────┘  │
└───────┼──────────────┼─────────────┼───────────┼────────┘
        │              │             │            │
        │        Next.js + React      │         │
        │        (S3 for media)   │         │
        │              │             │            │
        └──────────────┼─────────────┼───────────┘
                     │
              ┌──────▼──────┐
              │   CDN       │
              │  (Cloudflare)│
              └──────┬──────┘
                     │
              ┌──────▼──────┐
              │  API Gateway│
              │  (Fastify) │
              └──────┬──────┘
                     │
    ┌────────────────┼────────────────┐
    │                │                │
┌───▼────┐    ┌────▼────┐    ┌───▼─────┐
│  Auth  │    │  Core   │    │Webhooks │
│(Clerk) │    │ Service │    │ Handler │
└───┬────┘    └────┬────┘    └───┬─────┘
    │              │             │
    └──────────────┼─────────────┘
                  │
     ┌────────────┼────────────┐
     │            │            │
┌────▼─────┐┌───▼─────┐ ┌────▼─────┐
│ Workers  ││   LLM   │ │  Memory  │
│(Python) ││ Gateway │ │ (Redis) │
└────┬─────┘└────┬─────┘ └───┬─────┘
     │           │           │
     ▼           ▼           ▼
┌─────────┐ ┌────────┐ ┌────────┐
│Tool Ops │ │OpenAI  │ │ Postgres│
│(APIs)  │ │Anthropic│ │        │
└─────────┘ └────────┘ └────────┘
```

---

## 2. Database Schema (PostgreSQL)

### Users Table
```sql
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  name VARCHAR(255),
  company VARCHAR(255),
  industry VARCHAR(50),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  subscription_tier VARCHAR(20) DEFAULT 'free',
  subscription_status VARCHAR(20) DEFAULT 'active'
);

CREATE INDEX idx_users_industry ON users(industry);
CREATE INDEX idx_users_subscription ON users(subscription_tier);
```

### Integrations Table
```sql
CREATE TABLE integrations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id),
  provider VARCHAR(50) NOT NULL, -- 'google', 'stripe', 'slack', etc.
  access_token TEXT,
  refresh_token TEXT,
  expires_at TIMESTAMP,
  metadata JSONB,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_integrations_user ON integrations(user_id);
CREATE INDEX idx_integrations_provider ON integrations(provider);
```

### Agents Table
```sql
CREATE TABLE agents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id),
  name VARCHAR(100) NOT NULL,
  type VARCHAR(50) NOT NULL, -- 'lead_qualifier', 'appointment', 'invoice', etc.
  config JSONB DEFAULT '{}',
  is_active BOOLEAN DEFAULT true,
  schedule JSONB, -- {'type': 'realtime' | 'scheduled', 'cron': '...'}
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_agents_user ON agents(user_id);
CREATE INDEX idx_agents_type ON agents(type);
```

### Tasks Table
```sql
CREATE TABLE tasks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  agent_id UUID REFERENCES agents(id),
  user_id UUID REFERENCES users(id),
  input JSONB NOT NULL,
  output JSONB,
  status VARCHAR(20) DEFAULT 'pending', -- pending, running, completed, failed
  error TEXT,
  credits_used INTEGER DEFAULT 0,
  created_at TIMESTAMP DEFAULT NOW(),
  completed_at TIMESTAMP
);

CREATE INDEX idx_tasks_agent ON tasks(agent_id);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_created ON tasks(created_at DESC);
```

### Memory Table
```sql
CREATE TABLE memory (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id),
  agent_id UUID REFERENCES agents(id),
  session_id VARCHAR(100),
  role VARCHAR(20) NOT NULL, -- 'user' | 'assistant'
  content TEXT NOT NULL,
  metadata JSONB,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_memory_session ON memory(session_id, created_at);
CREATE INDEX idx_memory_user ON memory(user_id, created_at DESC);
```

---

## 3. API Endpoints

### Authentication (Clerk-managed)
- `POST /auth/callback` — OAuth callback

### Agents
| Method | Path | Description |
|--------|------|-------------|
| GET | /api/agents | List user's agents |
| POST | /api/agents | Create new agent |
| GET | /api/agents/:id | Get agent details |
| PATCH | /api/agents/:id | Update agent config |
| DELETE | /api/agents/:id | Delete agent |
| POST | /api/agents/:id/run | Trigger agent manually |

### Integrations
| Method | Path | Description |
|--------|------|-------------|
| GET | /api/integrations | List user's integrations |
| POST | /api/integrations/connect | Connect new integration |
| DELETE | /api/integrations/:id | Disconnect integration |
| GET | /api/integrations/:id/status | Check integration health |

### Tasks
| Method | Path | Description |
|--------|------|-------------|
| GET | /api/tasks | List tasks (with pagination) |
| GET | /api/tasks/:id | Get task details |
| POST | /api/tasks/:id/retry | Retry failed task |

### Webhooks
| Method | Path | Description |
|--------|------|-------------|
| POST | /webhooks/:provider | Receive webhook from provider |

### Analytics
| Method | Path | Description |
|--------|------|-------------|
| GET | /api/analytics/summary | Dashboard summary |
| GET | /api/analytics/usage | Usage by agent |

---

## 4. LLM Gateway (Python)

### Routing Logic
```python
# Priority: 1. Cheap → 2. Quality → 3. Fallback

async def route_request(prompt: str, context: dict) -> str:
    # 1. Try GPT-4o Mini (cheap, fast)
    if tokens < 8000:
        return await call_gpt4o_mini(prompt, context)
    
    # 2. Try Claude Haiku (quality)
    if tokens < 100000:
        return await call_claude_haiku(prompt, context)
    
    # 3. Fallback to GPT-4o
    return await call_gpt4o(prompt, context)
```

### Circuit Breaker
```python
# If > 3 failures in 10 minutes → circuit opens
# Fallback to cached responses
# Retry after 5 minutes
```

### Cost Tracking
```python
# Track per-user, per-agent usage
# Alert at 80% of limit
# Hard stop at 100%
```

---

## 5. Worker Architecture (Python + Celery)

### Task Flow
```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│  Queue   │───>│ Fetch    │───>│ Execute  │───>│  Store   │
│         │    │ Input   │    │ LLM Call │    │ Result  │
└──────────┘    └──────────┘    └──────────┘    └──────────┘
```

### Worker Tasks

#### Lead Qualifier
```python
@celery.task(name='lead_qualifier')
def process_lead(lead_data: dict):
    # 1. Parse lead data
    # 2. Score using LLM
    # 3. Generate qualification response
    # 4. Create follow-up task if qualified
    # 5. Log to memory
    return result
```

#### Appointment Booker
```python
@celery.task(name='appointment_booker')
def book_appointment(request: dict):
    # 1. Check calendar availability
    # 2. Propose time slots via LLM
    # 3. Confirm with user via email/SMS
    # 4. Create calendar event
    # 5. Send confirmation
    return result
```

#### Invoice Follow-up
```python
@celery.task(name='invoice_followup')
def send_invoice_reminder(invoice_id: str):
    # 1. Get invoice status
    # 2. Generate reminder via LLM
    # 3. Send via email/SMS
    # 4. Log attempt
    return result
```

---

## 6. Agent Configuration

### Default Config by Type
```json
{
  "lead_qualifier": {
    "triggers": ["new_lead", "form_submission"],
    "actions": ["email", "create_task", "notify"],
    "llm_params": {
      "model": "gpt-4o-mini",
      "temperature": 0.3,
      "max_tokens": 1000
    },
    "response_template": "professional_brief"
  },
  "appointment_booker": {
    "triggers": ["availability_query", "booking_request"],
    "actions": ["check_calendar", "send_proposal", "confirm"],
    "llm_params": {
      "model": "gpt-4o-mini",
      "temperature": 0.2,
      "max_tokens": 500
    }
  }
}
```

---

## 7. Security

### Data Protection
- **Encryption at rest**: AES-256 (PostgreSQL pgcrypto)
- **Encryption in transit**: TLS 1.3
- **Token storage**: Encrypted in DB, never logged

### Rate Limiting
- **Per-user**: 100 requests/minute
- **Per-agent**: 1000 tasks/day
- **Circuit breaker**: Opens after 10 failures

### Audit
- **All API calls**: Logged with user_id
- **Task history**: 90 days retention
- **Export**: User can export their data

---

## 8. Deployment

### Infrastructure (Railway)
```yaml
# railway.json
{
  "build": {
    "builder": "DOCKERFILE",
    "dockerfile": "Dockerfile"
  },
  "deploy": {
    "numReplicas": 2,
    "autoscale": {
      "min": 1,
      "max": 5
    }
  }
}
```

### Environment Variables
```
DATABASE_URL=postgresql://...
REDIS_URL=redis://...
OPENROUTER_API_KEY=...
ANTHROPIC_API_KEY=...
CLERK_PUBLISHABLE_KEY=...
CLERK_SECRET_KEY=...
```

### Dockerfile
```dockerfile
# Multi-stage build
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
```

---

## 9. Monitoring

### Health Checks
- `/health` — Basic liveness
- `/ready` — Full readiness (DB + Redis + LLM)

### Metrics (Prometheus)
- `agent_tasks_total` — Counter
- `agent_task_duration_seconds` — Histogram
- `llm_tokens_used` — Counter
- `api_requests_total` — Counter
- `error_rate` — Gauge

### Alerting
- **P1**: > 5% error rate
- **P2**: > 10% latency increase
- **P3**: > 1 task queue backup

---

## 10. Error Handling

### Error Codes
| Code | Meaning | Action |
|------|---------|--------|
| E1001 | LLM timeout | Retry with fallback |
| E1002 | LLM rate limit | Queue for retry |
| E1003 | Invalid input | Return error to user |
| E2001 | Integration expired | Prompt re-auth |
| E2002 | Integration disconnected | Alert user |
| E3001 | Task failed | Log + notify |
| E3002 | Task timeout | Retry once |

### Logging
```python
# Structured logging with trace_id
logger.info(
    "task_completed",
    task_id=task_id,
    agent_id=agent_id,
    duration_ms=duration_ms,
    credits_used=credits_used
)
```

---

*Document Status: Ready for Implementation*
*Last Updated: 2026-04-22*