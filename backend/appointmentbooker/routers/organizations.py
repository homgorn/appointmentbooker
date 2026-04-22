"""Organization endpoints."""
from uuid import UUID

from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from appointmentbooker.db import get_db
from appointmentbooker.models import Organization
from appointmentbooker.config import get_settings

router = APIRouter()
security = HTTPBearer()
settings = get_settings()


# Schemas
class OrganizationCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    phone: str | None = None
    timezone: str = "America/New_York"


class OrganizationResponse(BaseModel):
    id: str
    name: str
    slug: str
    email: str
    phone: str | None
    timezone: str
    subscription_tier: str
    subscription_status: str
    is_active: bool

    model_config = {"from_attributes": True}


class OrganizationUpdate(BaseModel):
    name: str | None = None
    phone: str | None = None
    timezone: str | None = None
    business_hours: str | None = None


# Helper functions
def generate_slug(name: str) -> str:
    """Generate URL-safe slug from name."""
    import re
    slug = re.sub(r"[^a-z0-9]", "-", name.lower())
    slug = re.sub(r"-+", "-", slug)
    return slug.strip("-")


async def get_current_organization(
    db: AsyncSession = Depends(get_db),
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> Organization:
    """Get current organization from JWT."""
    # TODO: Implement JWT validation
    # For now, return first org
    result = await db.execute(select(Organization).limit(1))
    org = result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return org


# Endpoints
@router.post("/organizations", response_model=OrganizationResponse, status_code=status.HTTP_201_CREATED)
async def create_organization(
    data: OrganizationCreate,
    db: AsyncSession = Depends(get_db),
):
    """Create a new organization."""
    # Generate unique slug
    base_slug = generate_slug(data.name)
    slug = base_slug
    counter = 1
    while True:
        existing = await db.execute(
            select(Organization).where(Organization.slug == slug)
        )
        if not existing.scalar_one_or_none():
            break
        slug = f"{base_slug}-{counter}"
        counter += 1

    # Determine tier based on setup fees
    # Solo: $497, Team: $797, Agency: $1497
    tier = data.subscription_tier if hasattr(data, 'subscription_tier') else "solo"

    org = Organization(
        name=data.name,
        slug=slug,
        email=data.email,
        phone=data.phone,
        timezone=data.timezone,
        subscription_tier="solo",
        subscription_status="trialing",
    )
    db.add(org)
    await db.commit()
    await db.refresh(org)
    return org


@router.get("/organizations/me", response_model=OrganizationResponse)
async def get_my_organization(
    org: Organization = Depends(get_current_organization),
):
    """Get current organization."""
    return org


@router.patch("/organizations/me", response_model=OrganizationResponse)
async def update_my_organization(
    data: OrganizationUpdate,
    org: Organization = Depends(get_current_organization),
    db: AsyncSession = Depends(get_db),
):
    """Update current organization."""
    if data.name is not None:
        org.name = data.name
    if data.phone is not None:
        org.phone = data.phone
    if data.timezone is not None:
        org.timezone = data.timezone
    if data.business_hours is not None:
        org.business_hours = data.business_hours

    await db.commit()
    await db.refresh(org)
    return org


@router.get("/organizations/me/billing")
async def get_billing_info(
    org: Organization = Depends(get_current_organization),
):
    """Get billing information."""
    tier = org.subscription_tier
    if tier == "solo":
        return {
            "tier": "solo",
            "setup_fee": settings.solo_setup_fee,
            "monthly_fee": settings.solo_monthly_fee,
            "included_calls": settings.solo_included_calls,
            "overage_per_call": settings.overage_per_call,
        }
    elif tier == "team":
        return {
            "tier": "team",
            "setup_fee": settings.team_setup_fee,
            "monthly_fee": settings.team_monthly_fee,
            "included_calls": settings.team_included_calls,
            "overage_per_call": settings.overage_per_call,
        }
    else:
        return {
            "tier": "agency",
            "setup_fee": settings.agency_setup_fee,
            "monthly_fee": settings.agency_monthly_fee,
            "included_calls": "unlimited",
            "overage_per_call": 0,
        }