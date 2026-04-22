# Security & Operations Gap Analysis
## Beyond Technical: What Else We Missed

---

## 🔐 SECURITY GAPS

### 1. Data Encryption

| Gap | Risk | Missing |
|-----|------|---------|
| At rest (DB) | DB leak = all calls exposed | pgcrypto not enabled |
| In transit | MITM on calls | TLS 1.3 enforcement |
| Backups | Backup leak | Encrypted backup process |
| API responses | PII in logs | Log scrubbing |

**Fix:**
```sql
-- Enable pgcrypto
CREATE EXTENSION pgcrypto;

-- Encrypt sensitive columns
ALTER TABLE calls ADD COLUMN transcript_encrypted BYTEA;
ALTER TABLE callers ADD COLUMN phone_encrypted BYTEA;
```

---

### 2. API Security

| Gap | Risk | Missing |
|-----|------|---------|
| Rate limiting | API abuse | Per-org limits |
| API key management | Key leak | Key rotation |
| IP allowlisting | Unauthorized | Firewall rules |
| Request validation | Injection | Input sanitization |

**Fix:**
```python
# Rate limiting per organization
@rate_limit(requests=1000, window=3600, key="org_id")
async def handle_call(request):
    pass

# API key rotation
def rotate_api_key(org_id: str):
    old_key = get_current_key(org_id)
    new_key = generate_key()
    # Email org warning + new key
```

---

### 3. PII & Recording Storage

| Data | Retention | Encryption |
|------|-----------|------------|
| Call recordings | 90 days | Encrypt + key |
| Transcripts | 1 year | Encrypt + key |
| Caller phone # | Indefinite | Hash for analytics |
| Calendar data | While active | User-controlled |

**Missing from SPEC.md:**
```markdown
## Data Retention Policy

| Data Type | Retention | Access |
|-----------|-----------|--------|
| Recordings | 90 days | Customer download |
| Transcripts | 1 year | Dashboard |
| SMS | 30 days | Logs only |
| Billing | 7 years | Finance only |

## Deletion Process
- Customer requests → 30-day grace → Permanent delete
- Export available in JSON format
```

---

### 4. GDPR/CCPA Compliance

| Requirement | Status | Missing |
|-------------|--------|---------|
| Data processing agreement | ❌ | Contract |
| Cookie consent banner | ❌ | On website |
| Data export | ❌ | /api/export |
| Deletion API | ❌ | /api/delete |
| Privacy Policy | ❌ | /privacy |
| EU representation | ❌ | EU partner |

**Fix (add to terms/):**
```
terms/
├── PrivacyPolicy.md    # Published on site
├── CookiePolicy.md    # Cookie consent
├── GDPR DPA.md       # For EU customers
└── DataExport.md     # User self-service
```

---

### 5. Vendor Security (Third-Party Risk)

| Vendor | Data Shared | Risk | Controls |
|--------|------------|------|---------|
| Twilio | Phone numbers, calls | Provider breach | Contract review |
| OpenRouter | Call transcripts | Provider leak | Encryption |
| Google Calendar | Calendar data | OAuth scope limited | Periodic audit |
| Stripe | Billing | PCI compliance | No card storage |
| Vercel/Infra | Full application | Infrastructure | SOC 2 |

**Missing:**
- Vendor security questionnaire
- Vendor SLA review process
- Data processing agreements with all vendors

---

### 6. Infrastructure Security

| Gap | Missing |
|-----|---------|
| WAF | Cloudflare Pro |
| DDoS protection | Rate limiting + CDN |
| Logging | Centralized logs |
| SIEM | No alerting |
| Penetration testing | Annual pen test |
| Vulnerability scan | Weekly automated |
| Incident response | Runbook |

---

## 🏢 OPERATIONS GAPS

### 7. Incident Response

| Missing | Impact |
|---------|--------|
| Status page | Customers ask "is it down?" |
| Status page URL | status.appointmentbooker.ai |
| Incident runbook | "What do we do?" |
| Communication template | "How to tell customers" |
| Post-incident review | No learning |

**Fix: Add to operations/**
```markdown
## incidents/runbook.md

## P0: Complete Outage
1. Check status page (already created?)
2. Post to @appointmentbooker status
3. Email affected customers
4. Root cause analysis within 24h

## P1: Partial Outage
1. Check Twilio status
2. Post to status page "degraded"
3. Monitor

## P2: Security Incident
1. Isolate affected systems
2. Notify customers within 72h
3. Report to authorities if required
```

---

### 8. Support Operations

| Gap | Missing |
|-----|---------|
| Support hours | 9-5 only? 24/7? |
| SLA | "We'll respond in..." |
| Escalation | Who to escalate to? |
| Knowledge base | Help center |
| Support contact | support@ or chat? |

**Missing from SPEC.md:**
```markdown
## Support Terms

| Tier | Support Channel | Response Time |
|------|----------------|--------------|
| Solo | Email only | 48 hours |
| Team | Email + Chat | 24 hours |
| Agency | Phone + Email | 4 hours |

## Escallation Ladder
1. AI FAQ → 2 min
2. Email → 48 hours  
3. Phone (Team+) → 4 hours
4. Engineer (P0) → 1 hour
```

---

### 9. Monitoring & Alerting

| Missing | Impact |
|---------|--------|
| Uptime SLAs | Can't prove 99.9% |
| Error budgets | Untracked |
| Customer dashboards | No visibility |
| Usage alerts | Surprise bills |

**Add to VoiceAgent:**
```python
# Missing metrics:
- customer_calls_total
- customer_calls_failed
- intent_classification_accuracy
- booking_confirmation_rate
- average_call_duration
- customer_nps_score
```

---

### 10. Business Continuity

| Missing | Risk |
|---------|------|
| Backup strategy | Data loss |
| Recovery plan | Long downtime |
| Single point of failure | Everything dies |
| Region failure | Can't recover |

**Fix:**
```markdown
## Backup & Recovery

| Component | Backup | RTO | RPO |
|-----------|--------|-----|-----|
| Database | Continuous | 1 hour | 5 min |
| Config | Git | 1 hour | 0 |
| Voicemail | Twilio | N/A | N/A |
| Calendar | OAuth | Real-time | 0 |

## Recovery Scenarios

| Scenario | Impact | Recovery |
|----------|--------|----------|
| DB loss | Full restore | 1 hour |
| Twilio down | No calls | Failover to VoIP |
| LLM down | No AI | Voicemail fallback |
| Region down | Full downtime | Multi-region |
```

---

## 💰 BUSINESS GAPS

### 11. Revenue & Billing

| Missing | Risk |
|---------|------|
| Proration | Overcharging |
| Failed payment | Service stop without notice |
| Refund request | No policy |
| Annual discount | Not calculated |
| Tax handling | Tax compliance |
| Currency handling | Only USD? |

**Fix:**
```python
# Stripe billing gaps:
- proration_behavior: "always_invoice"
- payment_behavior: "pending_tab"
- invoice_creation: True
- receipt_email: True
```

---

### 12. Customer Health Scoring

| Missing | Impact |
|---------|--------|
| Health score | Churn surprises |
| "At risk" definition | No early warning |
| Intervention triggers | Too late |

**Add to store:**
```python
# Health score model
def calculate_health_score(customer):
    calls_made = get_calls(customer.id, days=30)
    bookings = get_bookings(customer.id, days=30)
    nps = get_nps(customer.id)
    support_tickets = get_tickets(customer.id, days=30)

    score = (
        calls_made * 0.3 +
        bookings * 0.4 +
        nps * 0.2 +
        (1 - support_tickets/10) * 0.1
    )

    if score < 0.3:
        trigger_at_risk_email(customer)
```

---

### 13. Churn Analysis

| Missing | Impact |
|---------|--------|
| Churn reasons | Can't improve |
| Cohort analysis | No trends |
| Win-back campaign | Lost revenue |

**Add to analytics:**
```python
# Churn tracking table
churn_surveys = Table(
    "churn_surveys",
    Column("id", UUID),
    Column("customer_id", UUID),
    Column("reason", String),  # "price", "quality", "competitor", "other"
    Column("nps_detractor", Boolean),
    Column("would_return", Boolean),
    Column("feedback", Text)
)
```

---

## 🌍 MARKET GAPS

### 14. International

| Missing | Impact |
|---------|--------|
| Non-US pricing | Can't charge EU customers |
| Localization | English only |
| Payment methods | Only card? |
| Legal entities | US-only? |

**Add to roadmap:**
```markdown
## International (Phase 5+)

| Market | Pricing | Language | Payment |
|--------|---------|----------|---------|
| Canada | $67 CAD | EN+FR | Card |
| UK | £50 | EN | Card |
| EU | €60 | EN+local | SEPA, card |
| Australia | $80 AUD | EN | Card |

Requirements:
- Stripe Global
- Localentity
- Tax calculation
```

---

### 15. Partnerships

| Missing | Impact |
|---------|--------|
| Partner program | No channel |
| Referral terms | Legal issues |
| Affiliate tracking | Can't track |
| Reseller agreement | No channel |

**Add:**
```markdown
## Partner Tiers

| Partner | Discount | Requirements |
|---------|----------|--------------|
| Referral | $50/referral | None |
| Integrator | 20% | Jobber/ServiceTitan |
| Reseller | 30% + support | 10+ customers |
| Enterprise | Custom | Contract |

## Partner Agreement
- Partner Agreement PDF
- Affiliate link tracking
- Partner portal (Phase 3)
```

---

## 📋 COMPLETE GAP SUMMARY

### Security (P0)
| Gap | Fix |
|-----|-----|
| Encryption at rest | pgcrypto enable + key rotation |
| API rate limiting | Per-org limits in VoiceAgent |
| GDPR compliance | Privacy Policy + export |
| Vendor security | DPA with all vendors |

### Operations (P1)
| Gap | Fix |
|-----|-----|
| Status page | statuspage.io or custom |
| Incident runbook | Write + practice |
| Support SLAs | Document + communicate |
| Monitoring | Add customer metrics |

### Business (P1)
| Gap | Fix |
|-----|-----|
| Health scoring | Add to store |
| Churn tracking | Survey + analysis |
| Proration | Implement in Stripe |
| Partnership terms | Legal + portal |

### International (P2)
| Gap | Fix |
|-----|-----|
| Non-USD pricing | Add currencies |
| Multi-language | EN+ES Phase 3 |
| Legal entity | US only initially |

---

## 🎯 IMMEDIATE ACTION ITEMS

### Week 1 (Pre-launch)

| Priority | Item | Owner |
|----------|------|-------|
| P0 | Privacy Policy | Founder |
| P0 | Status page setup | Founder |
| P1 | GDPR export API | Contractor |
| P1 | Test backup restore | Founder |

### Week 2-4 (MVP)

| Priority | Item | Owner |
|----------|------|-------|
| P1 | Support SLA doc | Founder |
| P1 | Incident runbook | Founder |
| P1 | Health score model | Contractor |
| P2 | Partner terms | Founder |

### Post-PMF (Month 3+)

| Priority | Item | Owner |
|----------|------|-------|
| P2 | Pen test | External |
| P2 | SOC 2 preparation | Founder |
| P2 | Multi-currency | Contractor |

---

*Security & Operations Gaps Documented: 2026-04-22*
*Part of: Complete Gap Analysis Series*
*(Previous: MISSING_GAPS.md, GAP_ANALYSIS.md, CRITICAL_REVIEW_V2.md)*