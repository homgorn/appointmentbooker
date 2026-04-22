"""Phone number management endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Any
from uuid import UUID

from appointmentbooker.db import get_db
from appointmentbooker.models import Organization, PhoneNumber

router = APIRouter()
security = HTTPBearer()


# Schemas
class PhoneNumberCreate(BaseModel):
    phone_number: str = Field(..., pattern=r"^\+?[1-9]\d{1,14}$")


class PhoneNumberResponse(BaseModel):
    id: str
    phone_number: str
    provider: str
    is_active: bool
    is_default: bool

    model_config = {"from_attributes": True}


class PhoneNumberUpdate(BaseModel):
    is_default: bool | None = None
    is_active: bool | None = None


# Dependencies
async def get_current_org(
    db: AsyncSession = Depends(get_db),
    credentials: HTTPBearer = Depends(security),
) -> Organization:
    """Get current organization."""
    # TODO: Implement JWT validation
    from sqlalchemy import select
    result = await db.execute(select(Organization).limit(1))
    org = result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return org


# Endpoints
@router.get("/phone-numbers", response_model=list[PhoneNumberResponse])
async def list_phone_numbers(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """List phone numbers for organization."""
    from sqlalchemy import select

    result = await db.execute(
        select(PhoneNumber).where(PhoneNumber.organization_id == org.id)
    )
    return result.scalars().all()


@router.post("/phone-numbers", response_model=PhoneNumberResponse, status_code=status.HTTP_201_CREATED)
async def create_phone_number(
    data: PhoneNumberCreate,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Add a new phone number."""
    # Validate phone number format
    phone = data.phone_number.strip().replace(" ", "").replace("-", "")

    # Check if already exists
    from sqlalchemy import select
    existing = await db.execute(
        select(PhoneNumber).where(PhoneNumber.phone_number == phone)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=400,
            detail="Phone number already in use",
        )

    # Get default status
    is_default = False
    existing_nums = await db.execute(
        select(PhoneNumber).where(PhoneNumber.organization_id == org.id)
    )
    if not existing_nums.scalars().first():
        is_default = True

    pn = PhoneNumber(
        organization_id=org.id,
        phone_number=phone,
        provider="twilio",
        is_default=is_default,
    )
    db.add(pn)
    await db.commit()
    await db.refresh(pn)
    return pn


@router.get("/phone-numbers/{number_id}", response_model=PhoneNumberResponse)
async def get_phone_number(
    number_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Get phone number details."""
    from sqlalchemy import select

    result = await db.execute(
        select(PhoneNumber).where(
            PhoneNumber.id == number_id,
            PhoneNumber.organization_id == org.id,
        )
    )
    pn = result.scalar_one_or_none()
    if not pn:
        raise HTTPException(status_code=404, detail="Phone number not found")
    return pn


@router.patch("/phone-numbers/{number_id}", response_model=PhoneNumberResponse)
async def update_phone_number(
    number_id: UUID,
    data: PhoneNumberUpdate,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Update phone number."""
    from sqlalchemy import select, update

    result = await db.execute(
        select(PhoneNumber).where(
            PhoneNumber.id == number_id,
            PhoneNumber.organization_id == org.id,
        )
    )
    pn = result.scalar_one_or_none()
    if not pn:
        raise HTTPException(status_code=404, detail="Phone number not found")

    if data.is_default is not None and data.is_default:
        # Unset other defaults
        await db.execute(
            update(PhoneNumber)
            .where(PhoneNumber.organization_id == org.id)
            .values(is_default=False)
        )
        pn.is_default = True

    if data.is_active is not None:
        pn.is_active = data.is_active

    await db.commit()
    await db.refresh(pn)
    return pn


@router.delete("/phone-numbers/{number_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_phone_number(
    number_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Delete phone number."""
    from sqlalchemy import delete, select

    result = await db.execute(
        select(PhoneNumber).where(
            PhoneNumber.id == number_id,
            PhoneNumber.organization_id == org.id,
        )
    )
    pn = result.scalar_one_or_none()
    if not pn:
        raise HTTPException(status_code=404, detail="Phone number not found")

    await db.delete(pn)
    await db.commit()
    return None


@router.post("/phone-numbers/{number_id}/test")
async def test_phone_number(
    number_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Test phone number (make test call)."""
    from sqlalchemy import select

    result = await db.execute(
        select(PhoneNumber).where(
            PhoneNumber.id == number_id,
            PhoneNumber.organization_id == org.id,
        )
    )
    pn = result.scalar_one_or_none()
    if not pn:
        raise HTTPException(status_code=404, detail="Phone number not found")

    # TODO: Implement Twilio test call
    return {"status": "test_initiated", "phone_number": pn.phone_number}