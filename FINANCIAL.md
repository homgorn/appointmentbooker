# AppointmentBooker AI — Financial Model

## 🚨 PIVOTED VERSION
**Based on Critical Review: Service Model + Vertical Focus**

---

## Summary

| Metric | Value |
|--------|-------|
| **Product** | AI Appointment Booking |
| **Target** | Home Services (HVAC, Plumbers) |
| **Model** | Setup fee + Monthly |
| **Pricing** | $497 setup + $67-147/mo |
| **TRACER** | 90% LLM cost reduction |

---

## 1. Pricing Strategy

### Final Pricing Tiers

| Tier | Setup | Monthly | Calls | TRACER | Target |
|------|-------|---------|-------|-------|--------|
| **Solo** | $497 | $67/mo | 75 | Yes | 1-tech business |
| **Team** | $797 | $147/mo | 200 | Yes | 2-5 tech business |
| **Agency** | $1,497 | $297/mo | Unlimited | Full LLM | 5+ business |

### Why This Works

| Old Model | New Model | Why |
|-----------|-----------|-----|
| $29 SaaS only | $297 + $47/mo | Covers onboarding cost |
| Hard to get $29 | Easier to get $297 | "Setup" feels like purchase |
| Support kills margin | Setup = onboarding budget | $297 covers first month support |

---

## 2. Revenue Model

### Conservative Scenario

| Month | Solo Customers | Team Customers | Setup Revenue | MRR | Total Revenue |
|-------|--------------|---------------|--------------|-----|---------------|
| 1 | 3 | 1 | $1,190 | $238 | $1,428 |
| 2 | 5 | 2 | $2,385 | $530 | $2,915 |
| 3 | 8 | 3 | $3,579 | $847 | $4,426 |
| 4 | 12 | 4 | $5,468 | $1,212 | $6,680 |
| 5 | 16 | 5 | $7,357 | $1,577 | $8,934 |
| 6 | 20 | 7 | $10,235 | $2,089 | $12,324 |

### Expected Scenario

| Month | Solo Customers | Team Customers | Setup Revenue | MRR | Total Revenue |
|-------|--------------|---------------|--------------|-----|---------------|
| 1 | 5 | 2 | $2,385 | $530 | $2,915 |
| 2 | 10 | 3 | $4,770 | $960 | $5,730 |
| 3 | 15 | 5 | $7,155 | $1,440 | $8,595 |
| 4 | 22 | 7 | $10,543 | $2,024 | $12,567 |
| 5 | 30 | 10 | $14,890 | $2,790 | $17,680 |
| 6 | 40 | 14 | $21,890 | $4,058 | $25,948 |

---

## 3. Cost Structure

### Fixed Costs (Monthly)

| Category | Cost | Notes |
|----------|------|-------|
| **Infrastructure** | | |
| VoiceAgent hosting | $50 | Self-hosted on Railway |
| Supabase (PostgreSQL) | $25 | |
| Twilio (phone numbers) | $30 | ~30 numbers |
| **TRACER + LLM** | | |
| OpenRouter | $30 | ~3K calls (vs $150 without TRACER) |
| ONNX runtime | $0 | Local inference |
| **Tools** | | |
| Domain + SSL | $10 | |
| **Total** | **$145** | vs $385 without TRACER |

### TRACER Savings Calculation
| Without TRACER | With TRACER | Savings |
|-----------------|------------|---------|
| $150/mo LLM | $30/mo LLM | 80% |
| Plus ONNX | Included | Free |
| Net savings | | $120/mo | |
| Email (Resend) | $10 | |
| **Total Fixed** | **$395** | |

### Variable Costs (Per Customer)

| Cost | Per Customer |
|------|--------------|
| Twilio usage | ~$5/mo |
| LLM tokens | ~$3/mo |
| Support (~30 min) | ~$10/mo |
| **Total** | **$18/mo** |

---

## 4. Unit Economics

### Per Customer (Solo Tier)

| Metric | Value |
|--------|-------|
| Setup Revenue | $297 |
| Monthly Revenue | $47 |
| Monthly COGS | $18 |
| Gross Margin | $29 (62%) |
| First Year Revenue | $297 + ($47×12) = $861 |
| First Year COGS | $18×12 = $216 |
| First Year Gross Profit | $645 |

### CAC Analysis

| Channel | CAC | Notes |
|---------|-----|-------|
| Google Local | $30 | "HVAC near me" |
| Facebook | $50 | Local groups |
| Direct sales | $20 | Door-to-door |
| Referral | $0 | $50 credit |

**Average CAC:** $35

### LTV:CAC

| Metric | Value |
|--------|-------|
| LTV (12 months) | $861 |
| CAC | $35 |
| LTV:CAC | **24.6:1** ✓ |

---

## 5. Break-even Analysis

### Customer Break-even
```
Fixed Costs ÷ (ARPU - COGS) = Break-even
$395 ÷ ($47 - $18) = 14 customers
```

### Cash Flow

| Month | Revenue | Costs | Profit | Cash Balance |
|-------|---------|-------|--------|---------------|
| 1 | $2,915 | $395 | +$2,520 | +$2,520 |
| 2 | $5,730 | $395 | +$5,335 | +$7,855 |
| 3 | $8,595 | $395 | +$8,200 | +$16,055 |
| 4 | $12,567 | $395 | +$12,172 | +$28,227 |
| 5 | $17,680 | $395 | +$17,285 | +$45,512 |
| 6 | $25,948 | $553 | +$25,395 | +$70,907 |

---

## 6. Investment Required

### Pre-launch (Month 0)
| Category | Cost |
|----------|------|
| MVP Development | $3,000 |
| Landing Page | $300 |
| Legal | $300 |
| Initial Ads | $1,000 |
| **Total** | **$4,600** |

### Post-launch (Months 1-6)
| Category | Cost |
|----------|------|
| Marketing ($1K/mo) | $6,000 |
| Support ($500/mo) | $3,000 |
| Infrastructure | $2,400 |
| **Total** | **$11,400** |

### Total 6-Month Investment
```
$4,600 + $11,400 = $16,000
```

---

## 7. Success Metrics

### 90-Day Targets
| Metric | Target |
|--------|--------|
| Customers | 20 |
| Setup Revenue | $6,000 |
| MRR | $1,000 |
| NPS | > 40 |

### 12-Month Targets
| Metric | Target |
|--------|--------|
| Customers | 100 |
| Annual Revenue | $100,000+ |
| Profit | $50,000+ |

---

## 8. Exit / Scale Options

### Option 1: Bootstrap Profitable
- $50K+ profit/year by month 12
- No outside funding needed
- Slow organic growth

### Option 2: Small Round
- Raise $100K at $500K pre
- Scale to 5 cities
- Hire sales team

### Option 3: Acqui-hire
- Sell to home service CRM
- Typical multiple: 2-3× ARR
- At 100 customers × $70/mo = $84K ARR → $170-250K exit

---

## 9. Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| LLM fails on calls | Human fallback: voicemail |
| Integration breaks | Test suite + monitoring |
| Competition | Focus on ONE vertical |
| Support overload | Setup fee = onboarding budget |

---

## 10. Validation Checklist

Before building, must have:

- [ ] 5 pre-orders paid ($297 each)
- [ ] Tested with 10 real phone calls
- [ ] Google Calendar OAuth working
- [ ] Twilio phone number running
- [ ] Demo video recorded

---

*Financial Model Updated: 2026-04-22*
*Based on: Critical Review pivot*