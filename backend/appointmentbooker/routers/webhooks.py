"""Webhook endpoints."""
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, status
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from appointmentbooker.db import get_db
from appointmentbooker.models import Organization, WebhookDelivery

router = APIRouter()
security = HTTPBearer()


class WebhookCreate(BaseModel):
    url: str
    event_types: list[str]  # booking.created, booking.updated, call.completed


class WebhookResponse(BaseModel):
    id: str
    url: str
    event_type: str
    attempts: int
    status: str
    created_at: str

    model_config = {"from_attributes": True}


async def get_current_org(
    db: AsyncSession = Depends(get_db),
    credentials: HTTPBearer = Depends(security),
) -> Organization:
    result = await db.execute(select(Organization).limit(1))
    org = result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return org


# Endpoints
@router.get("/webhooks", response_model=list[WebhookResponse])
async def list_webhooks(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """List webhooks."""
    result = await db.execute(
        select(WebhookDelivery).where(WebhookDelivery.organization_id == org.id)
    )
    return result.scalars().all()


@router.post("/webhooks/test")
async def test_webhook(
    url: str,
    event_type: str,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Test webhook delivery."""
    import httpx

    payload = {
        "event": event_type,
        "organization_id": str(org.id),
        "test": True,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.post(url, json=payload)
            return {
                "status": "success" if response.status_code < 400 else "failed",
                "status_code": response.status_code,
            }
    except Exception as e:
        return {"status": "failed", "error": str(e)}


from datetime import datetime, timezone