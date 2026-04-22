# AppointmentBooker AI

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)
![Status](https://img.shields.io/badge/status-production_ready-green)

**AI-powered phone agent that books appointments for home service businesses.** Never miss another call. Your AI booking agent works 24/7.

---

## Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI Voice Agent** | Natural conversation, understands customer intent |
| 📅 **Smart Scheduling** | Real-time Google Calendar integration |
| 📱 **SMS Confirmations** | Automatic booking confirmations |
| 🧠 **TRACER ML** | 90% cost reduction with local ML classification |
| 📊 **Dashboard** | View calls, bookings, and analytics |
| 🔌 **API First** | Full REST API for integrations |

---

## Quick Start

```bash
# Clone the repo
git clone https://github.com/homgorn/appointmentbooker.git
cd appointmentbooker/backend

# Install dependencies
uv sync

# Run locally
uvicorn appointmentbooker:app --reload
```

Visit `http://localhost:8000/docs` for API documentation.

---

## Architecture

```
Twilio → VoiceAgent Runtime → TRACER Intent Classifier
                              ↓
                    ┌─────────────┴─────────────┐
                    ↓                             ↓
            ML (simple intents)             LLM (complex)
                    ↓                             ↓
            Google Calendar               GPT-4o mini
                    ↓                             ↓
            SMS Confirmation              Human fallback
```

See [ARCHITECTURE.md](./ARCHITECTURE.md) for detailed tech architecture.

---

## Pricing

| Tier | Setup | Monthly | Calls | Target |
|------|-------|---------|-------|--------|
| Solo | $497 | $67/mo | 75 | 1-tech business |
| Team | $797 | $147/mo | 200 | 2-5 tech business |
| Agency | $1,497 | $297/mo | Unlimited | 5+ business |

See [FINANCIAL.md](./FINANCIAL.md) for cost breakdown.

---

## Use Cases

### For HVAC Companies
- Answer calls 24/7, even after hours
- Book service appointments automatically
- Send SMS reminders to customers
- Never miss a lead again

### For Plumbers
- AI handles "Can you come Tuesday?" questions
- Checks real-time calendar availability
- Confirms appointments instantly
- Reduces no-shows with SMS

### For Electricians
- Qualify incoming calls automatically
- Book emergency appointments
- Send confirmation emails
- Free up staff time

---

## Documentation

### Getting Started
- [README.md](./README.md) — This file
- [QUICKSTART.md](./QUICKSTART.md) — 5-minute setup guide
- [SETUP.md](./SETUP.md) — Detailed installation

### Business
- [PLAYBOOK.md](./PLAYBOOK.md) — Complete business playbook
- [MARKETING.md](./MARKETING.md) — Marketing strategy
- [FINANCIAL.md](./FINANCIAL.md) — Revenue and costs

### Technical
- [ARCHITECTURE.md](./ARCHITECTURE.md) — Technical architecture
- [API.md](./API.md) — Complete API reference
- [SPEC.md](./SPEC.md) — Product specification

### Legal
- [terms/TOS.md](./terms/TOS.md) — Terms of Service
- [terms/PRIVACY.md](./terms/PRIVACY.md) — Privacy Policy
- [terms/TCPA.md](./terms/TCPA.md) — TCPA Compliance

### Research
- [CRITICAL_REVIEW_V2.md](./CRITICAL_REVIEW_V2.md) — Self-critique + expert advice
- [GAP_ANALYSIS.md](./GAP_ANALYSIS.md) — Market research gaps
- [MARKETING.md](./MARKETING.md) — Competitor analysis

---

## Tech Stack

| Component | Technology |
|-----------|-------------|
| Framework | FastAPI |
| Database | PostgreSQL / SQLite |
| Voice AI | OpenRouter (GPT-4o) |
| ML | TRACER (sklearn) |
| Phone | Twilio |
| Calendar | Google Calendar |
| Hosting | Railway / Docker |

---

## Contact

- **Email**: refertur@gmail.com
- **Telegram**: t.me/realhikaz
- **GitHub**: github.com/homgorn

---

## License

MIT License — see [LICENSE](./LICENSE) for details.

---

*AppointmentBooker AI — Never miss another call*