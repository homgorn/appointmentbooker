"""Call management endpoints."""
from datetime import datetime, timezone
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from appointmentbooker.db import get_db
from appointmentbooker.models import Call, Organization, Caller

router = APIRouter()
security = HTTPBearer()


# Schemas
class CallResponse(BaseModel):
    id: str
    direction: str | None
    status: str
    intent: str | None
    duration_seconds: int
    started_at: datetime | None
    answered_at: datetime | None
    ended_at: datetime | None

    model_config = {"from_attributes": True}


class CallTranscriptResponse(BaseModel):
    id: str
    transcript: list | None
    recording_url: str | None
    duration_seconds: int
    intent: str | None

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
@router.get("/calls", response_model=list[CallResponse])
async def list_calls(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
    limit: int = 50,
    offset: int = 0,
):
    """List calls for organization."""
    query = (
        select(Call)
        .where(Call.organization_id == org.id)
        .order_by(Call.started_at.desc())
        .offset(offset)
        .limit(limit)
    )
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/calls/{call_id}", response_model=CallResponse)
async def get_call(
    call_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Get call details."""
    result = await db.execute(
        select(Call).where(
            Call.id == call_id,
            Call.organization_id == org.id,
        )
    )
    call = result.scalar_one_or_none()
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")
    return call


@router.get("/calls/{call_id}/transcript", response_model=CallTranscriptResponse)
async def get_call_transcript(
    call_id: UUID,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Get call transcript."""
    result = await db.execute(
        select(Call).where(
            Call.id == call_id,
            Call.organization_id == org.id,
        )
    )
    call = result.scalar_one_or_none()
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")

    return CallTranscriptResponse(
        id=str(call.id),
        transcript=call.transcript,
        recording_url=call.recording_url,
        duration_seconds=call.duration_seconds,
        intent=call.intent,
    )


@router.get("/calls/stats")
async def get_call_stats(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Get call statistics."""
    from sqlalchemy import func

    # Total calls
    total_result = await db.execute(
        select(func.count(Call.id))
        .where(Call.organization_id == org.id)
    )
    total_calls = total_result.scalar() or 0

    # Completed calls
    completed_result = await db.execute(
        select(func.count(Call.id))
        .where(
            Call.organization_id == org.id,
            Call.status == "completed",
        )
    )
    completed_calls = completed_result.scalar() or 0

    # Average duration
    avg_result = await db.execute(
        select(func.avg(Call.duration_seconds))
        .where(
            Call.organization_id == org.id,
            Call.status == "completed",
        )
    )
    avg_duration = avg_result.scalar() or 0

    # Calls by status
    status_result = await db.execute(
        select(Call.status, func.count(Call.id))
        .where(Call.organization_id == org.id)
        .group_by(Call.status)
    )
    by_status = {row[0]: row[1] for row in status_result.all()}

    return {
        "total_calls": total_calls,
        "completed_calls": completed_calls,
        "average_duration_seconds": int(avg_duration or 0),
        "by_status": by_status,
    }


@router.post("/calls/{call_id}/complete")
async def complete_call(
    call_id: UUID,
    intent: str | None = None,
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
):
    """Mark call as complete (internal endpoint for voice processing)."""
    result = await db.execute(
        select(Call).where(
            Call.id == call_id,
            Call.organization_id == org.id,
        )
    )
    call = result.scalar_one_or_none()
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")

    call.status = "completed"
    call.ended_at = datetime.now(timezone.utc)
    call.intent = intent

    if call.started_at:
        call.duration_seconds = int(
            (call.ended_at - call.started_at).total_seconds()
        )

    await db.commit()
    return {"status": "completed"}


# Internal: Start incoming call (called by webhook from Twilio)
@router.post("/calls/incoming")
async def start_incoming_call(
    phone_number: str,
    caller_id: str | None = None,
    db: AsyncSession = Depends(get_db),
):
    """Start incoming call (internal webhook)."""
    # Find organization by phone number
    from appointmentbooker.models import PhoneNumber

    pn_result = await db.execute(
        select(PhoneNumber).where(PhoneNumber.phone_number == phone_number)
    )
    pn = pn_result.scalar_one_or_none()
    if not pn:
        raise HTTPException(status_code=404, detail="Phone number not found")

    # Get or create caller
    caller = None
    if caller_id:
        caller_result = await db.execute(
            select(Caller).where(Caller.id == caller_id)
        )
        caller = caller_result.scalar_one_or_none()

    # Create call record
    call = Call(
        organization_id=pn.organization_id,
        caller_id=caller.id if caller else None,
        phone_number_id=pn.id,
        direction="inbound",
        status="ringing",
        started_at=datetime.now(timezone.utc),
    )
    db.add(call)
    await db.commit()
    await db.refresh(call)

    return {"call_id": str(call.id), "status": "started"}