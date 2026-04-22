"""Booking management endpoints."""
from datetime import datetime, timezone
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from appointmentbooker.db import get_db
from appointmentbooker.models import Booking, Organization

router = APIRouter()
security = HTTPBearer()


# Schemas
class BookingCreate(BaseModel):
    caller_name: str = Field(..., min_length=1)
    caller_phone: str = Field(..., pattern=r"^\+?[1-9]\d{1,14}$")
    service_type: str = Field(..., min_length=1)
    scheduled_at: datetime
    duration_minutes: int = Field(default=60, ge=15, le=480)
    notes: str | None = None


class BookingUpdate(BaseModel):
    scheduled_at: datetime | None = None
    status: str | None = None  # pending, confirmed, completed, canceled, no_show
    notes: str | None = None


class BookingResponse(BaseModel):
    id: str
    caller_name: str
    caller_phone: str
    service_type: str
    scheduled_at: datetime | None
    duration_minutes: int
    status: str
    notes: str | None
    confirmation_sent: bool
    created_at: datetime

    model_config = {"from_attributes": True}


async def get_current_org(
    db: AsyncSession = Depends(get_db),
    credentials: HTTPBearer = Depends(security),
) -> Organization:
    """Get current organization."""
    result = await db.execute(select(Organization).limit(1))
    org = result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return org


# Endpoints
@router.get("/bookings", response_model=list[BookingResponse])
async def list_bookings(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
    date: str | None = None,
    status: str | None = None,
    limit: int = 50,
    offset: int = 0,
):
    """List bookings for organization."""
    query = select(Booking).where(Booking.organization_id == org.id)

    if date:
        try:
            target_date = datetime.fromisoformat(date)
            query = query.where(
                Booking.scheduled_at >= target_date,
                Booking.scheduled_at < target_date.replace(hour=23, minute=59),
            )
        except ValueError:
            pass

    if status:
        query = query.where(Booking.status == status)

    query = query.order_by(Booking.scheduled_at.asc()).offset(offset).limit(limit)

    result = await db.execute(query)
    return result.scalars().all()


@router.get("/bookings/today", response_model=list[BookingResponse])
async def get_today_bookings(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Get today's bookings."""
    now = datetime.now(timezone.utc)
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = now.replace(hour=23, minute=59, second=59, microsecond=999999)

    query = (
        select(Booking)
        .where(
            Booking.organization_id == org.id,
            Booking.scheduled_at >= today_start,
            Booking.scheduled_at <= today_end,
        )
        .order_by(Booking.scheduled_at.asc())
    )

    result = await db.execute(query)
    return result.scalars().all()


@router.get("/bookings/{booking_id}", response_model=BookingResponse)
async def get_booking(
    booking_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Get booking details."""
    result = await db.execute(
        select(Booking).where(
            Booking.id == booking_id,
            Booking.organization_id == org.id,
        )
    )
    booking = result.scalar_one_or_none()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking


@router.post("/bookings", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
async def create_booking(
    data: BookingCreate,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Create new booking."""
    # Check for double booking
    existing = await db.execute(
        select(Booking).where(
            Booking.organization_id == org.id,
            Booking.scheduled_at == data.scheduled_at,
            Booking.status.in_(["pending", "confirmed"]),
        )
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=400,
            detail="Time slot already booked",
        )

    booking = Booking(
        organization_id=org.id,
        caller_name=data.caller_name,
        caller_phone=data.caller_phone,
        service_type=data.service_type,
        scheduled_at=data.scheduled_at,
        duration_minutes=data.duration_minutes,
        notes=data.notes,
        status="pending",
    )
    db.add(booking)
    await db.commit()
    await db.refresh(booking)

    # TODO: Send confirmation SMS
    # TODO: Create calendar event

    return booking


@router.patch("/bookings/{booking_id}", response_model=BookingResponse)
async def update_booking(
    booking_id: UUID,
    data: BookingUpdate,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Update booking."""
    result = await db.execute(
        select(Booking).where(
            Booking.id == booking_id,
            Booking.organization_id == org.id,
        )
    )
    booking = result.scalar_one_or_none()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if data.scheduled_at is not None:
        booking.scheduled_at = data.scheduled_at
    if data.status is not None:
        booking.status = data.status
    if data.notes is not None:
        booking.notes = data.notes

    await db.commit()
    await db.refresh(booking)
    return booking


@router.delete("/bookings/{booking_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_booking(
    booking_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Cancel/delete booking."""
    result = await db.execute(
        select(Booking).where(
            Booking.id == booking_id,
            Booking.organization_id == org.id,
        )
    )
    booking = result.scalar_one_or_none()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    booking.status = "canceled"
    await db.commit()
    return None