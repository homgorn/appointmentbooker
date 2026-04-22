# Gap Analysis — What We Missed
## Critical Review of Our Business Plan

---

## Executive Summary

After 30+ deep research queries, here are the **7 major gaps** we identified in our business plan, plus **8 missing elements** we completely overlooked.

---

## Gap 1: Competition is NOT Calendly

### What We Assumed
"Calendly doesn't do voice — we're different."

### Reality
- **Cal.com** has Cal.ai voice agent at $0.29/min
- **Retell** ($0.07/min) already does voice booking
- **Synthflow**, **Vapi**, **Bland** — all voice-first
- Even **Google Dialogflow** at $0.007/req

### Implication
The "AI voice booking" positioning is crowded. We need stronger differentiation.

### Fix
Position NOT as "AI booking" but as:
- "Receptionist replacement" (job-to-be-done)
- "Never miss another call" (outcome)
- For specific trade: "HVAC booking specialist"

---

## Gap 2: Real CAC is Higher Than $35

### What We Assumed
"CAC: $35 via Google Local Services Ads"

### Reality (from HVAC benchmarks)
| Channel | Real CPL (2026) |
|----------|-----------------|
| Google LSAs | $45-85 (not $25) |
| Google Search | $100-150 |
| Facebook Lead Ads | $25-60 |
| Cold calling | $150-300 |

Our $35 CAC assumes cheap channels that don't exist for this category.

### Fix
- Adjust LTV:CAC from 24:1 → more realistic 12:15:1
- Budget for higher CAC in early months
- Focus on referral program (CAC: $0)

---

## Gap 3: Pricing — We're Not Premium Enough

### What We Assumed
"$47/mo is premium (vs $29 free tools)"

### Reality Check
- ServiceTitan: $245-500/tech/month — businesses PAY
- Jobber: $29-349/mo — businesses PAY
- Housecall Pro: $59-299/mo — businesses PAY

Our $47/mo is actually **discount pricing** in this market.

### Fix
- Raise to $67/mo Solo, $147/mo Team
- Add premium tier at $247/mo
- The issue is NOT price — it's value demonstration

---

## Gap 4: Churn Risk — We Have No Defensive Moat

### What We Assumed
"Once they use us, they stay."

### Reality
- SMB software churn: 5-10% monthly in first year
- Voice AI is a LAYER — easily replaced
- Google Calendar sync works with ANY voice agent

### Missing Moat Elements
1. **Multi-calendar** (not just one Google account)
2. **CRM integration** — data lives in Jobber
3. **Invoicing** — revenue touchpoint
4. **Customer history** — context for booking
5. **Payments** — Stripe integration

### Fix
Either:
1. **Integrate** with Jobber/Housecall Pro as native
2. **Or own** the customer relationship with CRM-lite

---

## Gap 5: Voice Quality Will Make or Break Us

### What We Assumed
"GPT-4o voice is good enough."

### Research Finding
Voice quality ranking 2026:
1. **Retell + ElevenLabs** — best natural conversation
2. **Vapi + custom** — developer flexibility
3. **Bland** — good for outbound, OK for inbound

A 4-minute call at $0.07/min = $0.28.
A 4-minute call at $0.25/min = $1.00.

At 50 calls/month × 4 min × $0.15 = $30/mo just in voice.

### Fix
- Use Retell API (not custom), include voice in pricing
- Budget for ElevenLabs premium voice
- Test with real callers before launch

---

## Gap 6: Support is The Real Business Model

### What We Assumed
"$47/mo — we handle support from revenue."

### Reality Check
At $47/mo × 100 customers = $4,700 revenue
- 100 customers × 2 tickets × 30 min = 100 hours
- At $25/hour contractor rate = $2,500/month

This is 53% of revenue ONLY on support.

### Fix
- **Minimum viable support**: Email only, 24hr SLA
- **Self-serve onboarding**: Video + docs
- **Pricing to support**: $67/mo minimum
- **Support tiers**: $97/mo = priority support

---

## Gap 7: Outbound Sales Channel is Wrong

### What We Assumed
"Build it and they will come."

### Reality
- Cold email response rate: 3.43% (2026)
- Cold calling connect rate: 5%
- Average B2B sales cycle: 84 days

This is NOT a viral product. We need SALES.

### Fix
- **In-person sales** in target city
- **Local trade shows** and associations
- **Partnerships** with realtors, property managers
- **Referral program** paying $100+

---

## Completely Missing Elements

### 1. Customer Feedback Loop
We have NO mechanism for:
- NPS monitoring
- Call quality review
- Failure escalation triggers
- Customer advisory board

### 2. Seasonal Revenue Modeling
Home services are HIGHLY seasonal.
- HVAC: Summer/winter peaks
- Plumbing: Holiday peaks
- Budget should reflect: $0 in slow months?

### 3. Compliance & Legal
Missing:
- **TCPA** compliance for auto-dialing
- **Recording consent** disclosure
- **HIPAA** if medical info (rare but risk)
- **State-specific** virtual receptionist laws

### 4. Data Migration Story
How do they get FROM Calendly TO us?
- We expect data export problems
- No "import from" functionality
- Customer fears: "I lose my history"

### 5. Offline/Failure Scenarios
We didn't plan for:
- Twilio outage = no calls = no bookings
- LLM rate limit = calls drop
- Google Calendar API change = sync fails
- Holiday schedules — who handles?

### 6. Employee Training
Business owners need to TRAIN their staff:
- "When AI fails, customer needs human"
- "Here is when to escalate"
- "How to review AI transcriptions"

We have NO training materials.

### 7. Termination & Data Export
SMBs fear vendor lock-in:
- What happens when they cancel?
- Can they export their data?
- Is it in usable format?
- Do we delete customer data?

### 8. Success Metrics We Can't Measure
Our "90-day targets" assume we can track:
| Metric | Problem |
|--------|----------|
| Calls deflected | How measure? |
| Revenue saved | Customer self-report only |
| NPS | Requires survey infrastructure |
| System uptime | Need monitoring |

---

## The 3 Biggest Issues

### Issue 1: No Defensive Moat
**Problem**: Any voice AI can do what we do.
**Impact**: Churn will kill the business.
**Fix**: Own the customer relationship (CRM) OR integrate deeply (Jobber partnership)

### Issue 2: Support Economics Don't Work
**Problem**: At $47/mo, support costs 50%+ of revenue.
**Impact**: Negative unit economics at scale.
**Fix**: $67+/mo minimum OR 7-day trial max OR self-serve only

### Issue 3: We Can't Compete on Voice Alone
**Problem**: Retell/Vapi/Bland have better voice quality.
**Impact**: We lose on voice quality, win on simplicity.
**Fix**: Position as "done-for-you" service, not "voice AI platform"

---

## Revised Strategy

### New Positioning
**NOT**: "AI appointment booking software"
**BUT**: "Your virtual receptionist — we handle everything"

### New Pricing
| Tier | Setup | Monthly | Notes |
|------|-------|---------|-------|
| Solo | $497 | $67/mo | 75 calls, email support |
| Team | $797 | $147/mo | 200 calls, priority |
| Agency | $1,497 | $297/mo | Unlimited, integration |

### New Channel Strategy
1. **Direct sales**: In-person in target city
2. **Referral program**: $100 per paid referral
3. **Partner channel**: Real estate agents, property managers
4. **Google Local Services Ads**: For lead capture

### New Feature Priorities
1. **Call recording dashboard** — for QA
2. **Customer data import** — from previous systems
3. **Holiday hours setup** — automatic response
4. **Text/email fallback** — when voice fails
5. **Monthly call reports** — email summary

---

## What We Did NOT Know Before Research

| Learning | Source |
|----------|--------|
| Google Maps SEO = 28% purchase rate | First Page Sage |
| HVAC CPL = $100-150 on Google Ads | FieldCamp 2026 |
| Voice AI cost = $0.12-0.25 per minute | PxlPeak |
| SMB software churn = 8%/month average | Industry reports |
| ServiceTitan customers = $50K/year | User reports |
| Cold email reply = 3.43% average | Instantly 2026 |
| Sales cycle B2B = 84 days average | LinkedIn data |
| 80% AI projects failed in 2025 | Gartner |

---

*Gap Analysis Created: 2026-04-22*
*Based on: 30+ deep research queries + competitive analysis*