# SMB Agent Hub — Launch Kit

## Quick Start Checklist

### Pre-launch (Week 0)
- [ ] Finalize product name и branding
- [ ] Set up accounts (Railway, OpenRouter, Clerk)
- [ ] Create landing page template
- [ ] Write legal (Terms, Privacy Policy)
- [ ] Set up analytics (PostHog)

### Launch (Week 1-2)
- [ ] Deploy MVP to production
- [ ] Test all integrations
- [ ] Launch landing page
- [ ] Set up social accounts
- [ ] Write launch content (3 posts)

### First Users (Week 3-4)
- [ ] Get first 10 signups
- [ ] Get first 5 paid customers
- [ ] Collect feedback (NPS)
- [ ] Fix critical bugs
- [ ] Update pricing if needed

### Scale (Month 2-3)
- [ ] Reach 50 users
- [ ] Reach $5K MRR
- [ ] Launch blog/content
- [ ] Start paid ads
- [ ] Hire developer (if needed)

---

## Content Templates

### Landing Page Sections

1. **Hero**
   ```
   Headline: "Set it and forget it — AI that actually works for SMBs"
   Subhead: "Pre-trained agents ready in 15 minutes. No code, no setup headache."
   CTA: [Start Free Trial]
   ```

2. **Problem**
   ```
   Headline: "Manual processes are killing your team"
   Points:
   • 73% of SMBs still do tasks manually
   • Enterprise tools cost $500+/mo
   • You don't have time to learn complex software
   ```

3. **Solution**
   ```
   Headline: "AI agents that just work"
   Steps:
   1. Select your industry
   2. Connect your tools (Google, Email, Calendar)
   3. Let AI do the work
   ```

4. **Agents**
   ```
   Lead Qualifier: "Finds и scores leads automatically"
   Appointment Booker: "Handles scheduling 24/7"
   Invoice Follow-up: "Collects payments без awkwardness"
   Review Responder: "Answers reviews in minutes"
   ```

5. **Pricing**
   ```
   Starter: $29/mo — "Perfect for solopreneurs"
   Growth: $79/mo — "For growing businesses"
   Scale: $199/mo — "For teams"
   ```

6. **Social Proof** (placeholders)
   ```
   [X] businesses using us
   [Y] tasks completed
   [Z]% time saved
   ```

7. **FAQ**
   ```
   How long to set up? — 15 minutes
   Do I need coding? — No
   What tools can I connect? — Google, Email, Slack, Stripe, и more
   Can I cancel anytime? — Yes
   ```

### Email Templates

#### Welcome Email
```
Subject: Welcome to SMB Agent Hub! 🚀

Hi [NAME],

Thanks for signing up! Here's how to get started:

1. Go to [DASHBOARD_LINK]
2. Select your industry
3. Connect [GOOGLE_CALENDAR]
4. Launch your first agent

Need help? Reply to this email — I'm here to help.

Best,
[FOUNDER]
```

#### Onboarding Email (Day 3)
```
Subject: How's it going? 

Hi [NAME],

Just checking in — have you had a chance to try your agent?

If you need help, here's a quick guide:
[LINK_TO_VIDEO]

Reply and let me know how I can help!

Best,
[FOUNDER]
```

#### Upgrade Email (Day 14)
```
Subject: Your free trial — last 7 days

Hi [NAME],

Your trial ends in 7 days. If you're ready to continue:

[UPGRADE_LINK]

Special launch pricing: [DISCOUNT] for first 3 months.

Best,
[FOUNDER]
```

---

## Social Media Templates

### LinkedIn Post (Launch)
```
🚀 Finally, AI that SMBs can actually use

After 6 months of building, we're launching SMB Agent Hub — pre-trained AI agents that work out of the box.

No complex setup. No $500/mo enterprise pricing. Just plug and play.

Set up in 15 minutes. Start free → [LINK]

#AI #SMB #Startup #Automation
```

### Twitter/X Thread
```
🧵 Building AI for SMBs is harder than it looks

Here's what we learned:

1/ Enterprise tools ignore SMBs ($500+/mo is crazy)
2/ No-code tools still require setup (not "no-code")
3/ SMBs need *pre-trained* solutions

That's why we built SMB Agent Hub 🧵
```

---

## Analytics Setup

### Essential Events (PostHog)

| Event | Trigger | Properties |
|------|---------|------------|
| sign_up | User registration | source, vertical |
| agent_created | Agent setup complete | type, vertical |
| task_completed | Task finishes | agent_type, duration |
| integration_connected | OAuth complete | provider |
| upgrade_tier | Subscription change | from_tier, to_tier |

### Dashboards

1. **Product** — Signups, tasks, success rate
2. **Revenue** — MRR, ARR, churn
3. **Marketing** — CAC, channels, conversion

---

## Support Resources

### Help Center Pages
- Getting started guide
- Integration setup guides
- Agent configuration
- Pricing FAQ
- Troubleshooting

### Support Channels
- Email: support@smbagenthub.com
- In-app: Chat widget
- Documentation: docs.smbagenthub.com

---

## Launch Metrics

### Daily Check (First 30 Days)

| Metric | Target |
|--------|--------|
| Signups | 3/day |
| Activation | > 50% |
| Tasks attempted | 10/day |
| Errors | < 5% |
| NPS | > 30 |

### Weekly Check

| Metric | Target |
|--------|--------|
| New users | 20+ |
| Paid conversions | 5+ |
| MRR growth | > 20% |
| Support tickets | < 10 |

---

## Quick Wins

### Growth Hacks
1. Product Hunt launch — get featured
2. Indie Hackers post — share journey
3. Reddit r/smallbusiness — help and promoteself
4. LinkedIn — cold outreach to SMB founders
5. Twitter — AI Twitter community engagement

### Content Ideas
1. "Why 94% SMBs don't use AI" — problem awareness
2. "My first 50 signups" — launch story
3. "SMB automation in 15 minutes" — product demo
4. "How I'm validating before building" — customer dev
5. Monthly stats posts — transparency

---

*Document Status: Ready for Launch*
*Last Updated: 2026-04-22*