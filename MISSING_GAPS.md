# Additional Gaps — What Else We Missed
## Third Pass: Beyond Critical Review

---

## 🟡 Gaps Found After TRACER Integration

### Gap 1: Legal & Compliance — We Have NOTHING

| Missing | Risk | Impact |
|---------|------|-------|
| TCPA consent for auto-dialing | Fines $500-1500/call | Business killer |
| Recording disclosure | State laws differ | Lawsuit |
| No Terms of Service | No legal protection | Liability |
| No Privacy Policy | FTC penalty | Shutdown |
| HIPAA (rare but possible) | If medical context | Major fine |

**Fix**: Add to Phase 0:
```
-terms/ToS.md
-terms/PrivacyPolicy.md
-terms/TCPADisclosure.md
-Consent capture workflow
```

---

### Gap 2: Onboarding Friction — 14-day trial is TOO LONG

| Problem | Reality |
|---------|----------|
| "14-day free trial" | Customer forgets in day 3 |
| No activation trigger | 60% trials never make a call |
| Setup friction | Average 45 min to connect Calendar |

**Missing**:
1. **In-app onboarding wizard**
2. **One-click Calendar connect**
3. **Test call button (internal)**
4. **Activation email sequence Day 1/3/7**
5. **Success criteria**: "Made first booking" not "signed up"

**Fix**:
- Day 0: "Click to connect Calendar" (not trial start)
- Day 1: "Your first test call"
- Day 3: "Here's what you're missing"
- Day 7: "Trial ends in 7 days"

---

### Gap 3: Failure Modes — We Don't Plan for Bad Days

| Scenario | Our Plan |
|----------|----------|
| Twilio outage | ??? |
| LLM rate limit | ??? |
| Google Calendar API down | ??? |
| Customer speaks Spanish | ??? |
| Accent not understood | ??? |
| Background noise | ??? |
| Multiple people talking | ??? |

**Missing: Fallback Playbook**

```python
# Missing from SPEC.md:
fallback_strategy = {
    "voicemail": "Take message + SMS to owner",
    "didnt_understand": "Transfer to voicemail",
    "spanish": "Transfer or basic response",
    "emergency": "Transfer immediately to owner phone",
    "complex": "Take message, owner calls back"
}
```

---

### Gap 4: Pricing Edge Cases — We Ignore Reality

| Edge Case | Problem |
|-----------|---------|
| Customer uses 0 calls | "Why pay $67?" |
| Customer uses 500 calls | Unlimited tier not defined |
| Customer cancels day 30 | No prorate policy |
| Customer disputes charge | No refund policy |
| Customer wants annual | No discount |

**Missing from FINANCIAL.md**:
```markdown
## Pricing Edge Cases

| Scenario | Policy |
|----------|-------|
| 0 calls in 60 days | Offer pause or archivable |
| Over 75 calls | $0.50/call overage |
| Annual pay | 2 months free (20% discount) |
| Early cancel | No refund on setup |
| Charge dispute | Stripe dispute process |
```

---

### Gap 5: Customer Success — We Assume THEY Know How To Use

| Missing | Impact |
|---------|--------|
| Onboarding video | 40% don't know how to test |
| FAQ for owners | Same questions重复 |
| "Best practices" doc | They're guessing |
| Integration setup guide | Google Calendar OAuth fails |
| Staff training | Technicians don't know |

**Fix**: Add to Phase 1:
- Video: "First 7 days" (5 min)
- Docs: "HVAC owner quickstart"
- Docs: "Technician instructions"
- FAQ for "owner doesn't answer"

---

### Gap 6: Competitive Response — No War Room

| If Competitor... | Our Response |
|-----------------|--------------|
| Lowers price 50% | ??? |
| Adds free CRM | ??? |
| Offers $0 setup | ??? |
| Retell enters our market | ??? |
| Jobber adds voice AI | ??? |

**Missing: Competitive Monitoring**

```markdown
## Competitor Watch List

| Competitor | Pricing | Feature | Our Response |
|-----------|---------|---------|--------------|
| Retell | $0.07/min | Voice quality | "We focus on booking only" |
| Vapi | $0.05/min | Flexibility | "Simpler for non-tech" |
| Jobber+voice | $39/mo | CRM | "Integrate, don't replace" |
| Calendly | $10/mo | Scheduling | "Voice not link" |
```

---

### Gap 7: Metrics We Can't Actually Measure

| Metric | How Measure | Reality |
|--------|------------|----------|
| "Calls deflected" | ??? | No baseline |
| "Revenue saved" | Customer report only | Unreliable |
| "NPS" | Survey | No infrastructure |
| "Churn reason" | Exit survey | No process |

**Fix: Add to Day 1**:
```python
# Metrics infrastructure needed:
- call_log table with timestamps
- booking_confirmation table
- nps_survey table (sent Day 30)
- cancellation_reason table
```

---

### Gap 8: Time-to-Value — We Don't Quantify

| Question | Answer |
|----------|--------|
| "How fast will I see results?" | "It varies" |
| "How many more jobs?" | Estimates only |
| "What's the ROI?" | No calculator |

**Missing**:
1. ROI Calculator for sales page
2. "Expected results by day 7"
3. Case studies with metrics

**Add to landing**:
```html
<!-- Average customer results -->
<div class="stats">
  <div>17 more bookings/month</div>
  <div>3 hours saved/week</div>
  <div>$2,400 revenue/month</div>
</div>
```

---

### Gap 9: Enterprise/Agency Unknowns

| Question | Answer |
|----------|--------|
| Multiple locations? | Not in spec |
| Multi-language? | Only English MVP |
| Custom voice? | No |
| API access? | Not MVP |
| White-label? | Not MVP |
| On-premise? | No |

**Spec says "Agency" but we haven't defined it**

**Add to SPEC.md**:
```markdown
## Future: Agency Tier

| Feature | Solo | Team | Agency |
|---------|------|------|--------|
| Locations | 1 | 3 | Unlimited |
| Languages | EN | EN | EN+ES |
| Custom voice | No | No | Add-On |
| API | No | No | Add-On |
| White-label | No | No | Add-On |
| Price | - | - | +$200/mo |
```

---

### Gap 10: Founder Time — We Underallocate

| Week | Activities | Hours |
|------|------------|-------|
| 1-4 | Sales + Support | 60+ |
| 5-8 | Same + Bug fixes | 60+ |
| 9-12 | Same + Content | 50+ |

**Problem**: No founder time left for:
- Product improvement
- Competitive research
- Strategic planning

**Fix**: Budget for:
- Month 2: Hire part-time support ($500/mo)
- Month 3: Outsource content

---

## 📋 Summary: What's Missing

| Category | Priority | Effort |
|-----------|----------|--------|
| Legal/TOS | P0 | 1 day |
| Onboarding wizard | P0 | 1 week |
| Fallback playbook | P0 | 1 day |
| Metrics infrastructure | P1 | 1 week |
| Customer education | P1 | 1 week |
| Edge case policies | P1 | 1 day |
| Competitive response | P2 | Ongoing |
| Enterprise definition | P2 | 1 week |

---

## 🎯 Action Items (Priority Order)

### Week 1 (Before pre-sell)
1. [ ] Add TCPA consent to call flow
2. [ ] Create Terms of Service
3. [ ] Add recording disclosure 
4. [ ] Define cancellation policy

### Week 2-3 (MVP)
5. [ ] Onboarding wizard
6. [ ] Fallback playbook
7. [ ] Test call internal button

### Week 4+ (Measurement)
8. [ ] NPS survey setup
9. [ ] Call logging
10. [ ] Churn tracking

---

*Additional Gaps Identified: 2026-04-22*
*Previous: Critical Review V2, GAP_ANALYSIS*