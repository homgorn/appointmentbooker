# AppointmentBooker AI — Product Specification

## 🚨 IMPORTANT UPDATE (Critical Review Applied)

Based on expert feedback, we've pivoted to:

**Before:** "AI platform for all SMBs"  
**After:** "AI that books appointments for home services"

---

## 1. Product Overview

### Product Name
**AppointmentBooker AI** — AI Appointment Booking for Home Services

### Tagline
"Never miss another appointment. Your AI booking agent works 24/7."

### The One Problem We Solve

| Problem | Quantified |
|---------|------------|
| Home services miss 30%+ calls | $10K-50K lost revenue/year |
| "Can you come Tuesday at 2pm?" — endless SMS | Customer frustration |
| Scheduling eats 2-4 hours/day | Owner burnout |

### The One Solution

An AI agent that:
1. Answers incoming calls/texts about booking
2. Checks real-time availability
3. Confirms appointment — done

---

## 2. Target Customer

### ONE Vertical: Home Services (USA)
- HVAC technicians
- Plumbers  
- Electricians
- Handymen
- Cleaning services

### ONE ICP (Ideal Customer Profile)
| Criteria | Specification |
|----------|---------------|
| Revenue | $100K-500K/year |
| Employees | 1-10 technicians |
| Location | Single city focus |
| Current scheduling | Phone + paper OR basic CRM |
| Pain | Missing calls, scheduling time |

---

## 3. Product Features

### MVP Features (Must Have)

| Feature | Description |
|---------|-------------|
| **Call Handling** | VoIP phone number → AI answers |
| **Availability Check** | Real-time Google Calendar sync |
| **Booking Confirmation** | Propose → Confirm → Add to calendar |
| **SMS Notifications** | Confirmation + reminder |
| **Dashboard** | View today's appointments |

### Not MVP (Wait until PMF proven)

| Feature | Reason |
|---------|--------|
| Multi-agent | Focus on ONE |
| Custom workflows | Too complex |
| API access | Enterprise only |
| White-label | Service first |

---

## 4. User Flow

```
1. Customer calls business phone
2. AI answers: "Hi, this is [Business]. How can I help?"
3. Customer: "I need service Tuesday"
4. AI checks Google Calendar availability
5. AI: "I have 2pm or 4pm. Which works?"
6. Customer: "2pm works"
7. AI confirms → Adds to calendar → Sends SMS
8. Owner gets notification
```

---

## 5. Tech Implementation

### Base: VoiceAgent (from bmad-project)
```
VoiceAgent repo has:
- FastAPI backend with 14 domain routers
- STT/LLM/TTS provider adapters
- Scheduling logic + calendar sync
- Multi-tenant with API keys
- Control plane (operator UI)
- Webhook worker
```

### Our Addition: TRACER for Intent Classification
```
TRACER:
- Trains on 100+ LLM responses
- Builds sklearn/ONNX surrogate model
- Routes 92% simple intents to ML
- Routes 8% complex to LLM

Result: LLM cost $0.15/call → $0.015/call
```

### Architecture (With TRACER)
```
Twilio → VoiceAgent Runtime → TRACER Intent Classifier
                              ↓
                    ┌─────────┴─────────┐
                    ↓                   ↓
            ML (simple           LLM (complex)
            "Book Tuesday"      "I have a weird 
                                          issue...")
                    ↓                   ↓
            Google Calendar     GPT-4o mini
                    ↓                   ↓
            SMS Confirm        Human handoff
```

### Why This Stack
- VoiceAgent — already built, tested, MIT licensed
- TRACER — reduces 90% LLM cost
- Google Calendar — already use
- Twilio — $1/month/test

---

## 6. Pricing (VALIDATED + TRACER)

| Tier | Setup | Monthly | Calls/mo | Voice AI |
|------|-------|---------|---------|----------|
| **Solo** | $497 | $67/mo | 75 | TRACER ML |
| **Team** | $797 | $147/mo | 200 | TRACER ML |
| **Agency** | $1,497 | $297/mo | Unlimited | Full LLM |

### Why This Pricing
- **TRACER** reduces LLM cost 90% ($0.15/call → $0.015/call)
- **Setup fee** — Covers onboarding + configuration
- **$67/mo** — Supports email support; phone = $147 tier

### Unit Economics (with TRACER)
| Metric | Value |
|--------|-------|
| Setup (COGS) | ~$50 (Twilio credits) |
| Monthly COGS | ~$8/customer (vs $18 without TRACER) |
| Gross Margin | 88%+ |
| CAC | $80 (Google LSAs + referral) |
| LTV | $67 × 24 = $1,608 |
| LTV:CAC | 20:1 |

---

## 7. Go-to-Market

### Phase 1: Direct Sales
- Target: 50 HVAC/plumbing businesses in ONE city
- Method:door-to-door + cold calls
- Price: $297 setup to validate

### Phase 2: Expansion
- After 10 paid: Scale to 5 more cities
- After 50 paid: Raise small round

---

## 8. Success Metrics (90-day)

| Metric | Target |
|--------|--------|
| Paid customers | 20 |
| MRR | $2,000 |
| Setup revenue | $5,000 |
| Customer NPS | > 50 |
| System uptime | > 99% |

---

## 9. Key Validation

### Must Answer Before Building
1. Will home services pay $47/mo for this?
2. Can we integrate with their Google Calendar?  
3. Does the AI understand dialect/accent?
4. What happens when it fails?

### Validation Test
- Pre-sell to 5 businesses before writing code
- Setup a demo for 2 real businesses
- Test 10 real calls

---

## 10. Competitive Advantage

| vs | Our Advantage |
|----|----------------|
| Receptionist ($30K+/yr) | $47/mo = 98% cheaper |
| voicemail | Real AI conversation |
| Callbee/Auto-answer | Human-like + booking |
| Zapier + AI | Complete solution |

---

*Document Status: REWRITE COMPLETE — Focused on ONE vertical*
*Last Updated: 2026-04-22*
*Based on: Critical Review feedback*