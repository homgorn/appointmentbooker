"""Integration management endpoints."""
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from appointmentbooker.db import get_db
from appointmentbooker.models import CalendarIntegration, Organization

router = APIRouter()
security = HTTPBearer()


class GoogleOAuthUrlResponse(BaseModel):
    url: str


class CalendarIntegrationResponse(BaseModel):
    id: str
    provider: str
    sync_enabled: bool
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
@router.get("/integrations/google/oauth-url", response_model=GoogleOAuthUrlResponse)
async def get_google_oauth_url(
    org: Organization = Depends(get_current_org),
):
    """Get Google OAuth URL."""
    from appointmentbooker.config import get_settings
    settings = get_settings()

    if not settings.google_client_id:
        raise HTTPException(status_code=503, detail="Google OAuth not configured")

    # Generate state for CSRF
    import secrets
    state = secrets.token_urlsafe(32)

    # Build OAuth URL
    from urllib.parse import urlencode
    params = urlencode({
        "client_id": settings.google_client_id,
        "redirect_uri": f"https://appointmentbooker.ai/api/v1/integrations/google/callback",
        "response_type": "code",
        "scope": "https://www.googleapis.com/auth/calendar",
        "access_type": "offline",
        "state": state,
    })

    url = f"https://accounts.google.com/o/oauth2/v2/auth?{params}"
    return GoogleOAuthUrlResponse(url=url)


@router.post("/integrations/google/callback")
async def google_oauth_callback(
    code: str,
    state: str,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Handle Google OAuth callback."""
    from appointmentbooker.config import get_settings
    import httpx
    settings = get_settings()

    if not settings.google_client_id:
        raise HTTPException(status_code=503, detail="Google OAuth not configured")

    # Exchange code for tokens
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://oauth2.googleapis.com/token",
            data={
                "client_id": settings.google_client_id,
                "client_secret": settings.google_client_secret,
                "code": code,
                "grant_type": "authorization_code",
                "redirect_uri": "https://appointmentbooker.ai/api/v1/integrations/google/callback",
            },
        )
        response.raise_for_status()
        data = response.json()

    # Save integration
    integration = CalendarIntegration(
        organization_id=org.id,
        provider="google",
        access_token=data["access_token"],
        refresh_token=data["refresh_token"],
        token_expires_at=None,  # Will be updated on use
    )
    db.add(integration)
    await db.commit()

    return {"status": "connected", "provider": "google"}


@router.get("/integrations", response_model=list[CalendarIntegrationResponse])
async def list_integrations(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """List integrations."""
    result = await db.execute(
        select(CalendarIntegration).where(
            CalendarIntegration.organization_id == org.id
        )
    )
    return result.scalars().all()


@router.delete("/integrations/{integration_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_integration(
    integration_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Delete integration."""
    result = await db.execute(
        select(CalendarIntegration).where(
            CalendarIntegration.id == integration_id,
            CalendarIntegration.organization_id == org.id,
        )
    )
    integration = result.scalar_one_or_none()
    if not integration:
        raise HTTPException(status_code=404, detail="Integration not found")

    await db.delete(integration)
    await db.commit()
    return None