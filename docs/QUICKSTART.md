# Quick Start Guide

**Get AppointmentBooker AI running in 5 minutes.**

---

## Prerequisites

| Requirement | Notes |
|--------------|-------|
| Python 3.12+ | `python --version` |
| Git | `git --version` |
| Twilio account | Free tier works |
| Google Calendar | For scheduling |

---

## Step 1: Clone the Code

```bash
git clone https://github.com/homgorn/appointmentbooker.git
cd appointmentbooker
```

---

## Step 2: Install Dependencies

```bash
cd backend
uv sync
```

---

## Step 3: Configure Environment

Create `.env` file:

```bash
# Required
AB_SECRET_KEY=your-secret-key-here
AB_DATABASE_URL=sqlite+aiosqlite:///./data.db

# Optional - for production features
AB_OPENROUTER_API_KEY=sk-or-...
AB_TWILIO_ACCOUNT_SID=AC...
AB_TWILIO_AUTH_TOKEN=...
AB_TWILIO_PHONE_NUMBER=+1...
AB_GOOGLE_CLIENT_ID=...
AB_GOOGLE_CLIENT_SECRET=...
```

---

## Step 4: Run the Server

```bash
# Development
uvicorn appointmentbooker:app --reload

# Production
docker build -t appointmentbooker .
docker run -p 8000:8000 appointmentbooker
```

---

## Step 5: Access the App

| URL | Description |
|-----|-------------|
| http://localhost:8000 | API base |
| http://localhost:8000/docs | API documentation |
| http://localhost:8000/health | Health check |

---

## Step 6: Register Your Organization

```bash
curl -X POST http://localhost:8000/api/v1/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "you@example.com",
    "password": "securepassword",
    "organization_name": "Your HVAC",
    "full_name": "Your Name"
  }'
```

---

## Step 7: Connect Phone Number

```bash
# Get auth token
TOKEN=$(curl -X POST http://localhost:8000/api/v1/token \
  -d "username=you@example.com&password=securepassword" \
  -s | jq -r '.access_token')

# Add phone number
curl -X POST http://localhost:8000/api/v1/phone-numbers \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"phone_number": "+15551234567"}'
```

---

## Step 8: Connect Google Calendar

1. Visit: `http://localhost:8000/api/v1/integrations/google/oauth-url`
2. Authorize with Google
3. Calendar syncs automatically

---

##Making Your First Test Call

```bash
# Use Twilio test credentials or your phone
# The AI will answer and help book!
```

---

## Next Steps

| Task | Link |
|------|------|
| Complete setup | [SETUP.md](./SETUP.md) |
| API reference | [API.md](./API.md) |
| Pricing | [FINANCIAL.md](./FINANCIAL.md) |

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Database not found" | Run: `touch data.db` |
| "Port in use" | Change port: `--port 8001` |
| "Twilio error" | Check credentials in `.env` |

---

## Questions?

- **Email**: refertur@gmail.com
- **Telegram**: t.me/realhikaz
- **GitHub**: github.com/homgorn

---

*5 minutes to your first AI booking agent*