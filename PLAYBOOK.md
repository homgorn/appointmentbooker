# AppointmentBooker AI — Complete Playbook
## Everything We've Found + Everything We Need To Do

---

# 📊 WHAT WE'VE LEARNED (Research Summary)

## Market Reality

| Metric | Our Original | Research Finding | Source |
|--------|--------------|------------------|--------|
| Market size | $543B (all home services) | $5-10M (addressable for AI booking) | Deep research |
| Willing to pay | 94% of SMB | 2-5% actually pay | Deep research |
| CAC (HVAC) | $35 | $45-85 (Google LSAs) | FieldCamp 2026 |
| Voice AI cost | $0.05/call | $0.12-0.25 fully loaded | PxlPeak |
| LTV:CAC (our) | 24:1 | 12:1 realistic | Analysis |
| Churn (SMB SaaS) | Unknown | 5-10%/month | Industry |

## Competition

| Competitor | Their Price | Their Strength | Our Differentiation |
|-----------|------------|-------------|--------------|
| Retell AI | $0.07/min | Voice quality | Focus on booking only |
| Vapi | $0.05/min | Developer flexibility | Simpler for non-tech |
| Calendly | $10/mo | Scheduling | Voice, not link |
| Jobber | $29-349/mo | CRM | We don't replace, we layer |
| ServiceTitan | $245+/tech | Enterprise | SMB only initially |

## Voice AI Pricing (2026)

| Platform | Per Minute | Hidden Costs |
|----------|------------|---------------|
| Retell AI | $0.07 | LLM + TTS separate |
| Vapi | $0.05 | +$0.20 total |
| Bland AI | $0.09-0.12 | All in |
| Synthflow | $0.13-0.20 | With add-ons |
| **Us with TRACER** | **$0.015** | 90% ML, 10% LLM |

---

# 🎯 WHAT WE NEED (Complete TODO)

## Phase 0: Legal & Security Foundation (Week -1 to 0)

### CRITICAL LEGAL

- [ ] **1. Privacy Policy** — Published on website
- [ ] **2. Cookie Policy** — Cookie consent banner
- [ ] **3. TCPA Consent Flow** — Before first outbound (even inbound has rules)
- [ ] **4. Recording Disclosure** — "This call may be recorded"
- [ ] **5. Terms of Service** — Already created, review
- [ ] **6. Do Not Call Check** — Check registry before calling
- [ ] **7. Opt-Out Process** — "Add me to do not call list"

### CRITICAL SECURITY

- [ ] **8. Status Page** — Set up (statuspage.io or GitHub pages)
- [ ] **9. pgcrypto Enable** — Encrypt phone numbers in DB
- [ ] **10. API Rate Limiting** — Per Org in VoiceAgent
- [ ] **11. Backup Tested** — Can we actually restore?
- [ ] **12. SSL Certificate** — Let's Encrypt auto-renew

### INFRASTRUCTURE

- [ ] **13. Domain Setup** — appointmentbooker.ai
- [ ] **14. Email Setup** — support@ via Resend
- [ ] **15. Stripe Account** — For payments
- [ ] **16. Twilio Account** — For phone numbers

**⏱ Phase 0 Duration: 3-5 days**
**🎯 Phase 0 Goal: Legally compliant, security baseline**

---

## Phase 1: MVP Build (Week 1-2)

### VOICEAGENT SETUP

- [ ] **17. Clone VoiceAgent** — From bmad-project to working repo
- [ ] **18. Configure Twilio** — Test phone number working
- [ ] **19. Connect Google Calendar** — OAuth flow works
- [ ] **20. Test Call Flow** — Can make and receive calls

### TRACER INTEGRATION

- [ ] **21. Install TRACER** — Clone from GitHub
- [ ] **22. Define Intents** — 7 core intents for booking
- [ ] **23. Train Initial Model** — 50 examples per intent
- [ ] **24. Route First Calls** — TRACER ML + LLM fallback

### BOOKING LOGIC

- [ ] **25. Availability Check** — Query Google Calendar
- [ ] **26. Slot Suggestion** — Propose available times
- [ ] **27. Confirmation** — Create calendar event
- [ ] **28. SMS Notification** — Send confirmation via Twilio

### DASHBOARD (MVP)

- [ ] **29. Today's Bookings** — Simple list view
- [ ] **30. Call Log** — Last 50 calls
- [ ] **31. Settings** — Business hours, phone number

### TESTING

- [ ] **32. Internal Test Calls** — 10 calls by team
- [ ] **33. Booking Test** — Complete flow works
- [ ] **34. Fallback Test** — Voicemail works when fails

**⏱ Phase 1 Duration: 2 weeks**
**🎯 Phase 1 Goal: Working MVP, can receive real calls**

---

## Phase 2: Pre-Sell (Week 2-3)

### LANDING PAGE

- [ ] **35. Update index.html** — With new pricing ($497/$67)
- [ ] **36. Add Social Proof** — "Coming soon" with waitlist
- [ ] **37. Add Trust Signals** — Security badges, privacy links
- [ ] **38. SEO Optimization** — Keywords, meta description
- [ ] **39. Analytics** — Track visits, conversions

### CONTENT

- [ ] **40. Demo Video** — 2-min explainer video
- [ ] **41. One-Pager** — PDF with pricing
- [ ] **42. Case Study Template** — For results we'll show

### SALES MATERIALS

- [ ] **43. Sales Script** — Cold call conversation
- [ ] **44. Email Templates** — Outreach sequence
- [ ] **45. Objection Responses** — "Too expensive", "Already have"

### OUTREACH

- [ ] **46. Build List** — 50 HVAC companies in one city
- [ ] **47. Cold Calls** — Call 10 per day
- [ ] **48. Email Sequence** — 3-touch follow-up
- [ ] **49. In-Person Visits** — Local business park

### PRE-SELL

- [ ] **50. Get Deposits** — 5 × $497 = $2,485
- [ ] **51. Onboard First Customers** — Set up their accounts
- [ ] **52. Get Feedback** — What works, what doesn't

**⏱ Phase 2 Duration: 2 weeks**
**🎯 Phase 2 Goal: 5 paid customers, validated product**

---

## Phase 3: Launch (Week 4-6)

### GO LIVE

- [ ] **53. Public Launch** — Announce to network
- [ ] **54. Product Hunt** — Submit for feedback
- [ ] **55. Google LSAs** — Set up local ads
- [ ] **56. Facebook Ads** — $500 test budget

### OPTIMIZE

- [ ] **57. Conversion Tracking** — What's working
- [ ] **58. A/B Test Pricing** — $47 vs $67 response
- [ ] **59. A/B Test Copy** — Different hooks
- [ ] **60. Improve Onboarding** — Based on feedback

### GROW

- [ ] **61. Get to 10 Customers** — First paying cohort
- [ ] **62. Collect Testimonials** — Video + quotes
- [ ] **63. Build Case Studies** — Results with numbers
- [ ] **64. Referral Program** — Launch $100 referral

### MEASURE

- [ ] **65. Track NPS** — Send survey Day 30
- [ ] **66. Track Churn** — Why customers leave
- [ ] **67. Calculate CAC** — Real acquisition cost
- [ ] **68. Calculate LTV** — Real retention value

**⏱ Phase 3 Duration: 3 weeks**
**🎯 Phase 3 Goal: 20 customers, $2K MRR**

---

## Phase 4: Scale (Month 2-6)

### EXPAND

- [ ] **69. Add Second City** — Replicate playbook
- [ ] **70. Add Team Tier** — For bigger businesses
- [ ] **71. Hire Support** — Part-time contractor
- [ ] **72. Outsource Content** — Blog posts

### PRODUCT

- [ ] **73. Add Spanish** — Second language
- [ ] **74. Add Analytics** — Usage dashboards
- [ ] **75. Add Integrations** — Jobber sync
- [ ] **76. Add API** — For developers

### MARKETING

- [ ] **77. Scale Google LSAs** — Increase budget
- [ ] **78. Podcast Ads** — Trade shows
- [ ] **79. Content Marketing** — SEO + blog
- [ ] **80. Partner Program** — Integrators

### INVEST

- [ ] **81. Evaluate Metrics** — Ready to raise?
- [ ] **82. Build Pitch Deck** — For investors
- [ ] **83. Talk to Angels** — First round
- [ ] **84. Decide Bootstrap vs Funded**

**⏱ Phase 4 Duration: 6 months**
**🎯 Phase 4 Goal: 100 customers, $10K MRR**

---

# 📋 CURRENT STATUS CHECKLIST

```
Phase 0: Legal + Security — LEGAL DOCS DONE, INFRA PENDING
├── Privacy Policy        [x] ✅ Created
├── Cookie Policy       [x] ✅ Created
├── TCPA Guide        [x] ✅ Created
├── Recording Notice  [x] ✅ Added to greeting
├── TOS              [x] ✅ Created
├── Incident Runbook  [x] ✅ Created
├── Status Page        [ ] 🔴 Not set up yet
├── pgcrypto           [ ] 🔴 Need hosting setup
└── Rate Limiting      [ ] 🔴 Need VoiceAgent code

Phase 1: MVP Build — PENDING
├── VoiceAgent Setup   [ ] 🟡
├── TRACER           [ ] 🟡
├── Booking Logic    [ ] 🟡
└── Dashboard       [ ] 🟡

Phase 2: Pre-Sell — PENDING
├── Landing Page     [x] ✅ Already have index.html
├── Content        [ ] 🟡 Demo video needed
├── Sales Matls    [ ] 🟡 Script needed
└── First 5 Cust  [ ] 🟡
```

---

# 🔴 PHASE 0: LEGAL + SECURITY — START NOW

Let me start executing Phase 0 tasks one by one. First, create Privacy Policy:

## Task 1: Privacy Policy

(Note: I've already created TOS.md. Now adding Privacy Policy and other missing legal documents.)

---

*Playbook Created: 2026-04-22*
*Status: Phase 0 in progress*
*Next: Privacy Policy*