# AppointmentBooker AI — Roadmap V2

## 🚨 FOUNDATION UPDATE: VoiceAgent + TRACER

**Based on:**
1. Existing `voiceagent` repo in bmad-project
2. TRACER (GitHub: adrida/tracer) — reduces LLM cost 90%

### How TRACER Works
- **Train**: Collect 100+ LLM responses to caller intents
- **Build**: Surrogate ML model (sklearn/ONNX)
- **Route**: Simple intents → ML, Complex → LLM
- **Result**: 92% calls handled locally at $0.01-0.02/call

### Cost Impact

| Scenario | LLM Cost/Call | With TRACER | Savings |
|----------|---------------|------------|---------|
| 50 calls/mo | $7.50 | $0.75 | 90% |
| 150 calls/mo | $22.50 | $2.25 | 90% |
| 500 calls/mo | $75.00 | $7.50 | 90% |

---

## Phase 0: Foundation (Weeks -2 to 0) — SKIP IF ALREADY HAVE CODE

**Goal:** Use VoiceAgent as base, add TRACER

### Tasks
| Week | Task | Deliverable |
|------|------|-------------|
| -2 | Clone voiceagent repo | Local copy |
| -1 | Add TRACER to runtime | Intent router |
| 0 | Test with 10 calls | Cost benchmark |

### Why VoiceAgent
- Already has: FastAPI, STT/LLM/TTS adapters, scheduling logic, control plane
- Already has: Multi-tenant, API keys, webhooks
- We add: TRACER + business logic layers

---

## TRACER Implementation Details

### Intent Classification Taxonomy (MVP)
```
intents/
├── booking_request      # "I need service Tuesday"
├── availability_check # "Do you have Friday open?"
├── pricing_inquiry    # "How much do you charge?"
├── general_question  # "What services do you offer?"
├── complaint        # "Your guy was late"
├── urgent_emergency # "My AC is flooding!"
└── [unknown]        # Fallback to LLM
```

### TRACER Routing Logic
```python
# pseudo: router.py
def route_call(transcript: str) -> Response:
    # 1. Classify intent with TRACER model
    intent = classifier.predict(transcript)
    confidence = classifier.confidence(transcript)

    # 2. If high confidence → use rules/ML
    if confidence > 0.95:
        return handle_intent_locally(intent, transcript)

    # 3. Otherwise → LLM
    return llm_handler.process(transcript)
```

### Training Data Collection
| Day | Source | Quantity |
|-----|--------|----------|
| 1-7 | Manual LLM calls | 100 |
| 8-14 | Customer calls | +200 |
| 15+ | Auto-collected | +daily |

---

## The Pivot (Business)

| Before | After |
|--------|-------|
| Platform for all SMBs | AI booking for home services |
| 5 agents | 1 agent (booking) |
| $29-199/mo | $497 + $67/mo |
| Self-serve | Concierge + TRACER |
| Build from scratch | Use VoiceAgent base |

---

## Phase 1: Validation (Weeks 1-4)

**Goal:** Pre-sell to 10 businesses

### Tasks
| Week | Task | Deliverable |
|------|------|-------------|
| 1 | Create landing page | index.html live |
| 1 | Set up Twilio | Test phone number |
| 1 | Record demo video | 2-min demo |
| 2 | Pre-sell to 5 businesses | $297 deposits |
| 3 | Build MVP | Working booking flow |
| 4 | Launch to first 5 | Live customers |

### Success Metrics
- 5 pre-orders paid
- 10 real calls tested
- Google Calendar sync working

---

## Phase 2: Launch (Weeks 5-8)

**Goal:** Get first 20 paying customers

### Tasks
| Week | Task |
|------|------|
| 5 | Fix bugs from Phase 1 |
| 5 | Launch on Product Hunt |
| 6 | Start local ads (HVAC, plumbers) |
| 6 | Get 5 more customers |
| 7 | Optimize conversion rate |
| 8 | Get to 20 customers |

### Success Metrics
- 20 customers
- $2K MRR
- NPS > 30

---

## Phase 3: Scale (Months 3-6)

**Goal:** Get to 100 customers

### Tasks
| Month | Focus |
|-------|--------|
| 3 | Expand to 2 more cities |
| 3 | Add Team tier |
| 4 | Add more verticals (electricians) |
| 4 | Hire part-time support |
| 5 | Launch referral program |
| 6 | Automate onboarding |

### Success Metrics
- 50 customers
- $5K MRR
- NPS > 40

---

## Phase 4: Growth (Months 7-12)

**Goal:** Market leader in local market

### Tasks
| Month | Focus |
|-------|--------|
| 7 | Raise small round ($100K) |
| 8 | Scale to 5 cities |
| 9 | Add CRM integrations |
| 10 | Add white-label |
| 11 | Launch partner program |
| 12 | Evaluate exit options |

### Success Metrics
- 100 customers
- $10K MRR
- Profitable

---

## The 5 Ideas (Original) — Revisited

After focusing on AppointmentBooker, here's how the other ideas map:

| Idea | Original | Pivot Approach |
|------|----------|------------------|
| 1. SMB Agent Hub | Platform | ✅ Now: AppointmentBooker |
| 2. Customer Intel | B2B analytics | Later: After profitable |
| 3. Content Platform | Marketing | Later: After profitable |
| 4. CustDev Agent | Validation | Complementary: Use for lead gen |
| 5. Vertical OS | Industry-specific | Later: After base works |

---

## Resource Allocation

### Team (Phase 1)
| Role | Who | Commitment |
|------|-----|------------|
| Founder | You | Full-time |
| Developer | Contractor | 20 hrs/week |
| Designer | Fiverr | As needed |

### Budget Allocation ($16K total)
| Category | Amount |
|----------|--------|
| Development | $8,000 |
| Marketing | $4,000 |
| Operations | $2,000 |
| Contingency | $2,000 |

---

## Key Milestones

### 🚀 MVP Launch (Week 4)
- [ ] Landing page live
- [ ] Phone number working
- [ ] 5 pre-orders

### 📈 Product Hunt (Week 6)
- [ ] 20 customers
- [ ] Featured on PH
- [ ] Working referral

### 🎯 100 Customers (Month 6)
- [ ] $5K MRR
- [ ] Profitable
- [ ] Team of 2

### 🏆 Market Leader (Month 12)
- [ ] 100+ customers
- [ ] $10K MRR
- [ ] Exit option

---

*Roadmap Updated: 2026-04-22*
*Based on: Critical Review pivot*