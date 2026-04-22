# AppointmentBooker AI — API Reference

## Base URL

```
Production: https://api.appointmentbooker.ai
Development: http://localhost:8000
```

---

## Authentication

### Register

```bash
POST /api/v1/register
Content-Type: application/json

{
  "email": "owner@business.com",
  "password": "securepassword123",
  "organization_name": "ABC Plumbing",
  "full_name": "John Smith"
}
```

Response:
```json
{
  "id": "uuid",
  "email": "owner@business.com",
  "full_name": "John Smith",
  "role": "admin",
  "organization_id": "uuid"
}
```

### Login

```bash
POST /api/v1/token
Content-Type: application/x-www-form-urlencoded

username=owner@business.com&password=securepassword123
```

Response:
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer"
}
```

### Get Current User

```bash
GET /api/v1/me
Authorization: Bearer {access_token}
```

---

## Organizations

### Get My Organization

```bash
GET /api/v1/organizations/me
Authorization: Bearer {access_token}
```

Response:
```json
{
  "id": "uuid",
  "name": "ABC Plumbing",
  "slug": "abc-plumbing",
  "email": "owner@business.com",
  "phone": "+1234567890",
  "timezone": "America/New_York",
  "subscription_tier": "solo",
  "subscription_status": "trialing",
  "is_active": true
}
```

### Update Organization

```bash
PATCH /api/v1/organizations/me
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "phone": "+1234567890",
  "business_hours": "Mon-Fri 9am-6pm EST"
}
```

### Get Billing Info

```bash
GET /api/v1/organizations/me/billing
Authorization: Bearer {access_token}
```

Response:
```json
{
  "tier": "solo",
  "setup_fee": 497,
  "monthly_fee": 67,
  "included_calls": 75,
  "overage_per_call": 50
}
```

---

## Phone Numbers

### List Phone Numbers

```bash
GET /api/v1/phone-numbers
Authorization: Bearer {access_token}
```

### Add Phone Number

```bash
POST /api/v1/phone-numbers
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "phone_number": "+1234567890"
}
```

### Update Phone Number

```bash
PATCH /api/v1/phone-numbers/{id}
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "is_default": true
}
```

### Delete Phone Number

```bash
DELETE /api/v1/phone-numbers/{id}
Authorization: Bearer {access_token}
```

### Test Phone Number

```bash
POST /api/v1/phone-numbers/{id}/test
Authorization: Bearer {access_token}
```

---

## Bookings

### List Bookings

```bash
GET /api/v1/bookings?limit=50&offset=0
Authorization: Bearer {access_token}
```

### Get Today's Bookings

```bash
GET /api/v1/bookings/today
Authorization: Bearer {access_token}
```

### Get Booking

```bash
GET /api/v1/bookings/{id}
Authorization: Bearer {access_token}
```

### Create Booking

```bash
POST /api/v1/bookings
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "caller_name": "Jane Doe",
  "caller_phone": "+1987654321",
  "service_type": "Plumbing repair",
  "scheduled_at": "2026-04-25T14:00:00Z",
  "duration_minutes": 60,
  "notes": "Leaking faucet"
}
```

### Update Booking

```bash
PATCH /api/v1/bookings/{id}
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "status": "confirmed",
  "scheduled_at": "2026-04-25T15:00:00Z"
}
```

### Cancel Booking

```bash
DELETE /api/v1/bookings/{id}
Authorization: Bearer {access_token}
```

---

## Calls

### List Calls

```bash
GET /api/v1/calls?limit=50&offset=0
Authorization: Bearer {access_token}
```

### Get Call

```bash
GET /api/v1/calls/{id}
Authorization: Bearer {access_token}
```

### Get Call Transcript

```bash
GET /api/v1/calls/{id}/transcript
Authorization: Bearer {access_token}
```

### Get Call Statistics

```bash
GET /api/v1/calls/stats
Authorization: Bearer {access_token}
```

Response:
```json
{
  "total_calls": 150,
  "completed_calls": 120,
  "average_duration_seconds": 180,
  "by_status": {
    "completed": 120,
    "voicemail": 20,
    "failed": 10
  }
}
```

---

## Integrations

### Get Google OAuth URL

```bash
GET /api/v1/integrations/google/oauth-url
Authorization: Bearer {access_token}
```

Response:
```json
{
  "url": "https://accounts.google.com/o/oauth2/v2/auth?..."
}
```

### Handle OAuth Callback

```bash
POST /api/v1/integrations/google/callback
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "code": "...",
  "state": "..."
}
```

### List Integrations

```bash
GET /api/v1/integrations
Authorization: Bearer {access_token}
```

### Delete Integration

```bash
DELETE /api/v1/integrations/{id}
Authorization: Bearer {access_token}
```

---

## Metrics

### Get Usage Summary

```bash
GET /api/v1/metrics/summary?days=30
Authorization: Bearer {access_token}
```

Response:
```json
{
  "period_days": 30,
  "calls": 75,
  "bookings": 45,
  "sms": 50,
  "tracer_hits": 68,
  "llm_calls": 7
}
```

### Get Daily Metrics

```bash
GET /api/v1/metrics/daily?days=30
Authorization: Bearer {access_token}
```

---

## Webhooks

### List Webhook Deliveries

```bash
GET /api/v1/webhooks
Authorization: Bearer {access_token}
```

### Test Webhook

```bash
POST /api/v1/webhooks/test
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "url": "https://your-server.com/webhook",
  "event_type": "booking.created"
}
```

---

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not found |
| 422 | Validation error |
| 429 | Rate limited |
| 500 | Internal error |

---

## Rate Limits

- **API**: 60 requests/minute per organization
- **Voice calls**: Per subscription tier
- **Webhooks**: 10 attempts with exponential backoff

---

## Webhook Events

| Event | Description |
|------|-------------|
| `booking.created` | New booking created |
| `booking.confirmed` | Booking confirmed |
| `booking.canceled` | Booking canceled |
| `call.completed` | Call finished |
| `call.voicemail` | Caller left voicemail |

---

*API Version: 0.1.0*
*Last Updated: 2026-04-22*