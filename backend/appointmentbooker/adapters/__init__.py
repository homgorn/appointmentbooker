"""Adapters for external providers."""
import asyncio
import base64
import hashlib
import hmac
import json
from datetime import datetime, timezone
from typing import Any

import httpx
from structlog.stdlib import get_logger

logger = get_logger()


class CalendarAdapter:
    """Base class for calendar integrations."""

    async def get_availability(self, start: datetime, end: datetime) -> list[datetime]:
        """Get available time slots."""
        raise NotImplementedError

    async def create_event(
        self,
        title: str,
        start: datetime,
        end: datetime,
        attendees: list[str],
        description: str | None = None,
    ) -> str:
        """Create calendar event."""
        raise NotImplementedError

    async def delete_event(self, event_id: str) -> None:
        """Delete calendar event."""
        raise NotImplementedError


class GoogleCalendarAdapter(CalendarAdapter):
    """Google Calendar adapter."""

    def __init__(self, access_token: str, refresh_token: str, calendar_id: str = "primary"):
        self.access_token = access_token
        self.refresh_token = refresh_token
        self.calendar_id = calendar_id
        self.base_url = "https://www.googleapis.com/calendar/v3"

    async def _request(
        self,
        method: str,
        endpoint: str,
        json: dict | None = None,
    ) -> dict:
        """Make authenticated request."""
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

        async with httpx.AsyncClient() as client:
            response = await client.request(
                method,
                f"{self.base_url}/calendars/{self.calendar_id}/{endpoint}",
                json=json,
                headers=headers,
            )

            if response.status_code == 401:
                # Token expired, try refresh
                await self._refresh_token()
                headers["Authorization"] = f"Bearer {self.access_token}"
                response = await client.request(
                    method,
                    f"{self.base_url}/calendars/{self.calendar_id}/{endpoint}",
                    json=json,
                    headers=headers,
                )

            response.raise_for_status()
            return response.json() if response.content else {}

    async def _refresh_token(self) -> None:
        """Refresh access token."""
        from appointmentbooker.config import get_settings
        settings = get_settings()

        if not settings.google_client_id:
            raise ValueError("Google OAuth not configured")

        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://oauth2.googleapis.com/token",
                data={
                    "client_id": settings.google_client_id,
                    "client_secret": settings.google_client_secret,
                    "refresh_token": self.refresh_token,
                    "grant_type": "refresh_token",
                },
            )
            response.raise_for_status()
            data = response.json()
            self.access_token = data["access_token"]

    async def get_availability(self, start: datetime, end: datetime) -> list[datetime]:
        """Get busy time slots."""
        result = await self._request(
            "POST",
            "events/query",
            {
                "timeMin": start.isoformat(),
                "timeMax": end.isoformat(),
                "singleEvents": True,
                "fields": "items(start,end)",
            },
        )

        busy_slots = []
        for event in result.get("items", []):
            busy_slots.append(
                (event["start"]["dateTime"], event["end"]["dateTime"])
            )

        return busy_slots

    async def create_event(
        self,
        title: str,
        start: datetime,
        end: datetime,
        attendees: list[str],
        description: str | None = None,
    ) -> str:
        """Create calendar event."""
        result = await self._request(
            "POST",
            "events",
            {
                "summary": title,
                "description": description,
                "start": {"dateTime": start.isoformat()},
                "end": {"dateTime": end.isoformat()},
                "attendees": [{"email": email} for email in attendees],
                "reminders": {
                    "useDefault": False,
                    "overrides": [
                        {"method": "email", "minutes": 24 * 60},
                        {"method": "popup", "minutes": 30},
                    ],
                },
            },
        )
        return result.get("id", "")


class TwilioAdapter:
    """Twilio phone/SMS adapter."""

    def __init__(self, account_sid: str, auth_token: str, phone_number: str):
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.phone_number = phone_number
        self.base_url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}"

    async def make_call(self, to: str, twiml_url: str) -> str:
        """Make outbound call."""
        auth = base64.b64encode(f"{self.account_sid}:{self.auth_token}".encode()).decode()

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/Calls.json",
                data={
                    "To": to,
                    "From": self.phone_number,
                    "Url": twiml_url,
                },
                headers={"Authorization": f"Basic {auth}"},
            )
            response.raise_for_status()
            data = response.json()
            return data.get("sid", "")

    async def send_sms(self, to: str, body: str) -> str:
        """Send SMS."""
        auth = base64.b64encode(f"{self.account_sid}:{self.auth_token}".encode()).decode()

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/Messages.json",
                data={"To": to, "From": self.phone_number, "Body": body},
                headers={"Authorization": f"Basic {auth}"},
            )
            response.raise_for_status()
            data = response.json()
            return data.get("sid", "")

    def verify_signature(self, url: str, signature: str, body: str) -> bool:
        """Verify Twilio webhook signature."""
        if not signature:
            return False

        # Create signature
        to_sign = url + body
        signature_base64 = base64.b64encode(
            hmac.new(
                self.auth_token.encode(),
                to_sign.encode(),
                hashlib.sha1,
            ).digest()
        ).decode()

        return hmac.compare_digest(signature, signature_base64)


class OpenRouterAdapter:
    """OpenRouter LLM adapter."""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1"

    async def chat(
        self,
        messages: list[dict[str, str]],
        model: str = "openai/gpt-4o-mini",
        temperature: float = 0.2,
    ) -> str:
        """Send chat completion request."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://appointmentbooker.ai",
            "X-Title": "AppointmentBooker AI",
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/chat/completions",
                json={
                    "model": model,
                    "messages": messages,
                    "temperature": temperature,
                },
                headers=headers,
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]


class StripeAdapter:
    """Stripe payments adapter."""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.stripe.com/v1"

    async def create_customer(
        self,
        email: str,
        name: str | None = None,
        metadata: dict | None = None,
    ) -> dict:
        """Create Stripe customer."""
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/customers",
                data={
                    "email": email,
                    "name": name,
                    "metadata": metadata or {},
                },
                auth=(self.api_key, ""),
            )
            response.raise_for_status()
            return response.json()

    async def create_subscription(
        self,
        customer: str,
        price: str,
    ) -> dict:
        """Create subscription."""
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/subscriptions",
                data={
                    "customer": customer,
                    "items": [{"price": price}],
                },
                auth=(self.api_key, ""),
            )
            response.raise_for_status()
            return response.json()

    def construct_webhook_event(self, payload: bytes, signature: str, secret: str) -> dict:
        """Construct webhook event."""
        import webhook

        return webhook.construct_event(payload, signature, secret)