# TCPA Compliance Guide
## AppointmentBooker AI

**Legal Requirement**:Telecommunications Consumer Protection Act (TCPA)

---

## 1. What is TCPA?

TCPA regulates telemarketing calls and automated dialing. Violations:
- **$500-$1,500** per call
- **Class action** lawsuits possible
- **State attorney general** enforcement

---

## 2. Our Compliance Rules

### Inbound Calls (Your Customers Calling You)
✅ **Generally OK** — Customer initiated contact
⚠️ **But**: No automated marketing calls TO them without consent

### Outbound Calls (You Calling Back)
❌ **NEVER** unless:
- Customer gave express written consent
- Established business relationship (EBR) - customer purchased within 18 months
- Exempt (non-profit, B2B)

### SMS/Text
❌ **Very Restricted** — Written consent required for marketing

---

## 3. Consent Flow Implementation

### For Our Customers (The Businesses)

Before setup, customer must confirm:
```
□ We will not use this for unsolicited marketing calls
□ We have permission to call this number for business purposes
□ We will honor opt-out requests within 10 business days
```

### For Customer's Callers (Their Customers)

We add to call greeting:
```
"This call may be recorded and [BUSINESS NAME] may call you back regarding your service request."
```

**Important**: We do NOT make outbound calls. We only receive inbound.

---

## 4. Do Not Call Registry

### Before Any Outbound (If We Ever Do)
1. Check National DNC Registry: https://www.donotcall.gov
2. Check state-specific registries
3. Scrub against our own blocklist

### Blocked Number Management
```python
blocked_numbers = Table(
    "blocked_numbers",
    Column("phone", String),
    Column("blocked_at", DateTime),
    Column("reason", String),  # "customer_request", "dnc_registry"
    Column("customer_id", UUID)  # Whose customer requested
)
```

---

## 5. Opt-Out Process

### Voice Command
Customer's caller can say:
- "Add me to do not call list"
- "Remove my number"
- "Don't call me again"

### Processing
```python
def handle_optout(phone_number: str):
    # 1. Add to blocklist
    block_number(phone_number, "voice_request")
    
    # 2. Remove from any active campaigns
    remove_from_campaigns(phone_number)
    
    # 3. Log for compliance
    log_optout_request(phone_number)
    
    # 4. Confirm verbally
    speak("You're right. We've added your number to our do not call list.")
```

---

## 6. Recording Notice

Required in many states. We add automatically:

```python
def generate_greeting(business_name: str) -> str:
    return f"Thank you for calling {business_name}. This call may be recorded for quality assurance. How can we help you today?"
```

---

## 7. Internal Checklist

Before launch outbound features:
- [ ] Consult TCPA attorney (NOT optional for outbound)
- [ ] Implement consent logging
- [ ] Implement blocklist
- [ ] Set up DNC registry check
- [ ] Train team on rules
- [ ] Document compliance process

**NOTE**: For MVP, we RECEIVE calls only. This minimizes TCPA risk significantly.

---

## 8. State-Specific Rules

Some states have additional rules:
| State | Additional |
|-------|-----------|
| California | Written consent for calls, specific disclosure |
| Florida | Time windows (9am-9pm only) |
| Texas | Call record required |
| New York | No auto-dialing to residences |

We will start with ONE city and expand after validating compliance.

---

## 9. Emergency Exceptions

TCPA does NOT apply to:
-Emergency calls (not marketing)
-Political calls
-Non-profit organizations
-Informational calls (not sales)

Our use case (appointment booking) is informational, not sales/marketing. This helps.

---

## 10. Documentation We Keep

| Document | Retention |
|----------|----------|
| Customer consent forms | 5 years |
| Blocklist | Permanent |
| DNC check logs | 5 years |
| Complaint records | 5 years + |

---

## Summary: MVP Safe

**For MVP** (inbound only):
- ✅ We receive calls, don't make outbound
- ✅ Recording notice included
- ✅ Opt-out process available
- ✅ Generally compliant for informational calls

**When We Add Outbound**:
- ❌ Need attorney review
- ❌ Need consent tracking
- ❌ Need full compliance

---

*TCPA Compliance Guide: 2026-04-22*
*For MVP: Inbound calls = low risk*