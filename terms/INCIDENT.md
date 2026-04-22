# Incident Response Runbook
## AppointmentBooker AI — Operations

---

## Severity Levels

| Level | Definition | Response Time | Example |
|-------|-----------|-------------|---------|
| **P0** | Complete service down | 15 min | No calls can be received |
| **P1** | Major feature broken | 1 hour | AI not responding |
| **P2** | Minor feature | 4 hours | SMS not sending |
| **P3** | Non-critical | 24 hours | Dashboard slow |

---

## P0: Complete Outage — Response Steps

### Step 1: Detect & Confirm (0-5 min)
```bash
# Check status page first (don't rebuild while checking)
curl https://appointmentbooker.ai/health

# Check external monitoring
pingdom statuspage.io/d/appointmentbooker
```

### Step 2: Assess (5-15 min)
```
□ Is it us? → Check logs
□ Is it Twilio? → Check status.twilio.status.com
□ Is it OpenRouter? → Check status.openrouter.ai
□ Is it Google? → Check status.cloud.google.com

# If provider down → No action we can take → Update status → Notify customers
# If us → Continue
```

### Step 3: Communicate (15 min)
```
□ Post to status page: "We are investigating issues"
□ Email affected customers: "Some customers experiencing X"
□ Update Twitter/X bio if needed
```

### Step 4: Fix (1-4 hours)
```
□ Check recent deployments
□ Check error logs (Sentry)
□ Check resource usage (CPU/memory)
□ Check database connections

# If unknown cause:
□ Rollback last deployment
□ Restart services
□ Escalate to on-call
```

### Step 5: Resolve
```
□ Update status page: "Issue resolved"
□ Send resolution email to affected customers
□ Schedule post-mortem within 48 hours
```

---

## P1: AI Not Responding — Response Steps

### Step 1: Check AI Services
```bash
# Test AI endpoint
curl -X POST https://api.appointmentbooker.ai/test/ai \
  -d '{"test": "hello"}'

# Check OpenRouter API
curl https://openrouter.ai/status
```

### Step 2: Fallback to Voicemail
```bash
# Enable voicemail fallback
export VOICEMAIL_FALLBACK=true
# Restart service
```

### Step 3: Investigate
- Check API key validity
- Check rate limits
- Check model availability

---

## Common Issues & Fixes

| Issue | Symptoms | Fix |
|-------|----------|-----|
| Twilio down | "All calls fail" | Test fallback carrier or voicemail |
| OpenRouter rate limit | "AI timeout" | Add to queue, wait |
| Google Calendar auth | "Can't book" | Ask re-auth |
| Database full | "Save fails" | Clear old data |
| High latency | "Delays" | Scale horizontally |

---

## Communication Templates

### Template A: Outage Email
```
Subject: [RESOLVED] Service Issue - [TIME]

Hi [NAME],

We experienced a service interruption on [DATE] from [TIME] to [TIME] (UTC).

What happened: [ONE SENTENCE]

What we did: [WHAT YOU DID]

Current status: RESOLVED

If you have questions: support@appointmentbooker.ai

Best,
The AppointmentBooker Team
```

### Template B: Post-Mortem Email
```
Subject: Incident Report: [DATE]

Hi,

Here's what happened and what we're doing about it.

## Summary
[ONE PARAGRAPH]

## Root Cause
[WHAT CAUSED IT]

## Impact
[CUSTOMERS AFFECTED] customers experienced [DURATION] of downtime.

## Prevention
[WHAT WE'RE CHANGING]

We apologize for the inconvenience.

Best,
The AppointmentBooker Team
```

---

## Escalation Contacts

| Role | Name | Phone | Email |
|------|------|-------|------|
| Primary on-call | [YOU] | [PHONE] | [EMAIL] |
| Backup | [NAME] | [PHONE] | [EMAIL] |
| Twilio | Support | - | help@twilio.com |
| OpenRouter | Support | - | support@openrouter.ai |

---

## Post-Incident Review

Within 48 hours of P0/P1:
1. **What happened?**
2. **How did we detect?**
3. **How did we respond?**
4. **What went well?**
5. **What to improve?**
6. **Action items?**

Document in: `docs/incidents/YYYY-MM-DD.md`

---

## Prevention Checklist

- [ ] Automated monitoring (Pingdom Uptime Robot)
- [ ] Status page (GitHub Pages)
- [ ] Alerts to phone
- [ ] Runbook (this doc!)
- [ ] Regular testing (quarterly fire drill)

---

*Incident Response Runbook: 2026-04-22*
*Part of: Phase 0 Security*