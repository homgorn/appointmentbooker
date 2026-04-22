"""Metrics endpoints."""
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, Query
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from appointmentbooker.db import get_db
from appointmentbooker.models import Organization, UsageMetric, Call, Booking

router = APIRouter()
security = HTTPBearer()


async def get_current_org(
    db: AsyncSession = Depends(get_db),
    credentials: HTTPBearer = Depends(security),
) -> Organization:
    result = await db.execute(select(Organization).limit(1))
    org = result.scalar_one_or_none()
    return org


@router.get("/metrics/summary")
async def get_metrics_summary(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
    days: int = Query(default=30, ge=1, le=90),
):
    """Get usage summary."""
    since = datetime.now(timezone.utc) - timedelta(days=days)

    # Get metrics
    metrics_result = await db.execute(
        select(func.sum(UsageMetric.calls_count), func.sum(UsageMetric.bookings_created),
               func.sum(UsageMetric.sms_sent), func.sum(UsageMetric.tracer_hits),
               func.sum(UsageMetric.llm_calls))
        .where(
            UsageMetric.organization_id == org.id,
            UsageMetric.metric_date >= since,
        )
    )
    row = metrics_result.one()
    calls, bookings, sms, tracer_hits, llm_calls = row if row else (0, 0, 0, 0, 0)

    return {
        "period_days": days,
        "calls": calls or 0,
        "bookings": bookings or 0,
        "sms": sms or 0,
        "tracer_hits": tracer_hits or 0,
        "llm_calls": llm_calls or 0,
    }


@router.get("/metrics/daily")
async def get_daily_metrics(
    org: Organization = Depends(get_current_org),
    db: AsyncSession = Depends(get_db),
    days: int = Query(default=30, ge=1, le=90),
):
    """Get daily metrics."""
    since = datetime.now(timezone.utc) - timedelta(days=days)

    result = await db.execute(
        select(
            UsageMetric.metric_date,
            UsageMetric.calls_count,
            UsageMetric.bookings_created,
        )
        .where(
            UsageMetric.organization_id == org.id,
            UsageMetric.metric_date >= since,
        )
        .order_by(UsageMetric.metric_date.desc())
    )

    return [
        {
            "date": row[0].date() if row[0] else None,
            "calls": row[1] or 0,
            "bookings": row[2] or 0,
        }
        for row in result.all()
    ]