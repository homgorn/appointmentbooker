"""Test configuration."""
import pytest
import os
from uuid import uuid4


# Set test environment before importing app
os.environ["AB_ENVIRONMENT"] = "test"
os.environ["AB_SECRET_KEY"] = "test-secret-key-for-testing"


@pytest.fixture
def test_org_id():
    """Generate test organization ID."""
    return str(uuid4())


@pytest.fixture
def test_user_id():
    """Generate test user ID."""
    return str(uuid4())


@pytest.fixture
def test_call_id():
    """Generate test call ID."""
    return str(uuid4())


@pytest.fixture
def test_booking_id():
    """Generate test booking ID."""
    return str(uuid4())


@pytest.fixture
def sample_organization():
    """Sample organization data."""
    return {
        "name": "Test HVAC Company",
        "email": "test@hvac.example.com",
        "phone": "+15551234567",
        "timezone": "America/New_York",
    }


@pytest.fixture
def sample_booking():
    """Sample booking data."""
    from datetime import datetime, timezone

    return {
        "caller_name": "John Doe",
        "caller_phone": "+15559876543",
        "service_type": "AC Repair",
        "scheduled_at": datetime(2026, 4, 25, 14, 0, 0, tzinfo=timezone.utc),
        "duration_minutes": 60,
        "notes": "Annual maintenance",
    }


@pytest.fixture
def sample_call_data():
    """Sample call transcript data."""
    return [
        {"role": "assistant", "content": "Thank you for calling ABC Plumbing. How can I help you today?"},
        {"role": "user", "content": "Yes, I need AC repair. Do you have anything available this week?"},
        {"role": "assistant", "content": "Yes, we have Thursday at 2pm or Friday at 10am available. Which works better?"},
        {"role": "user", "content": "Thursday at 2pm works."},
    ]


@pytest.fixture
def sample_intent_examples():
    """Sample TRACER training examples."""
    return [
        ("I need a plumber", "booking_request"),
        ("Can you come Tuesday?", "booking_request"),
        ("Book service", "booking_request"),
        ("Do you have availability?", "availability_check"),
        ("When are you open?", "availability_check"),
        ("What's open?", "availability_check"),
        ("How much do you charge?", "pricing_inquiry"),
        ("What's the price?", "pricing_inquiry"),
        ("What services do you offer?", "general_question"),
        ("emergency", "urgent_emergency"),
    ]


# Mark all tests as asyncio
pytest_plugins = ["pytest_asyncio"]