# SMB Agent Hub — PRD

## Overview

| Field | Value |
|-------|-------|
| **Product** | SMB Agent Hub |
| **Type** | B2B SaaS |
| **Stage** | MVP |
| **Launch** | Q2 2026 |
| **Target Users** | SMBs 5-50 employees |
| **Vertical** | Home services, real estate, legal, financial advisors |

---

## Problem Statement

### Customer Pain Points

| Pain | Evidence | Impact |
|------|----------|-------|
| Manual follow-up on leads | Lose 80% without follow-up | Lost revenue |
| Missed appointments | 30% no-show rate | Wasted time |
| Overdue invoices | 20% > 30 days | Cash flow |
| Unanswered reviews | 70% ignore | Reputation |
| Low inventory | Stockouts | Lost sales |

### Why Now

- **58% US SMBs** already use gen AI (2x growth in 2 years)
- **LLM costs dropped 99%** since 2023
- **No enterprise players** focused on SMB

---

## Product Requirements

### Functional Requirements

| Feature | Priority | Description |
|---------|----------|-------------|
| Lead Qualifier | P0 | Score leads, create tasks |
| Email Integration | P0 | Send/receive via SMTP |
| Calendar Integration | P0 | Read/write Google Calendar |
| Dashboard | P0 | View tasks, analytics |
| User Auth | P0 | Sign up, login, logout |
| Subscription | P1 | Manage tier, payment |
| Twilio Integration | P1 | SMS notifications |
| Appointment Booker | P1 | Full booking flow |
| Custom Agents | P2 | Build own agents |
| API Access | P2 | Programmatic access |

### Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| Setup time | < 15 min |
| Task success rate | > 95% |
| API latency | < 500ms |
| Uptime | > 99.5% |
| Error rate | < 5% |

---

## User Stories

### Story 1: New Lead Follow-up
```
As a: Auto shop owner
I want: AI to follow up on new leads automatically
So that: I don't lose potential customers

Acceptance Criteria:
• New lead from form triggers Lead Qualifier agent
• Agent scores lead (hot/warm/cold)
• Agent sends follow-up email with relevant info
• Task logged in activity feed
```

### Story 2: Appointment Booking
```
As a: Real estate agent
I want: AI to handle scheduling requests
So that: I focus on showing houses, not scheduling

Acceptance Criteria:
• Client requests appointment via email
• Agent checks Google Calendar for availability
• Agent proposes 3 time slots
• Client confirms → Event created
```

### Story 3: Invoice Follow-up
```
As a: Consultant
I want: AI to remind about overdue invoices
So that: I get paid faster without awkwardness

Acceptance Criteria:
• Daily check for invoices > 30 days overdue
• Agent sends polite reminder via email/SMS
• If no response in 7 days → escalate to owner
```

---

## Design Guidelines

### Visual Design

| Element | Value |
|---------|-------|
| Primary color | #2563EB (blue) |
| Secondary color | #10B981 (green) |
| Background | #FFFFFF |
| Text | #1F2937 |
| Accent | #F59E0B (orange) |

### Typography
- Headings: Inter, bold
- Body: Inter, regular
- Monospace: JetBrains Mono

### Layout
- Max width: 1200px
- Padding: 24px
- Border radius: 8px
- Card shadows: sm

---

## Acceptance Criteria

### Launch Criteria
- [ ] 10 signups from target verticals
- [ ] 3 paid customers
- [ ] > 80% successful task completion
- [ ] Setup time < 30 minutes
- [ ] NPS > 20

### Scale Criteria
- [ ] 100 users
- [ ] $10K MRR
- [ ] > 95% task success
- [ ] Setup time < 15 minutes
- [ ] NPS > 40

---

*Document Status: Ready for Development*
*Last Updated: 2026-04-22*