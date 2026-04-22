"""Tests for authentication."""
import pytest
from httpx import AsyncClient, ASGITransport
from appointmentbooker import create_app


@pytest.fixture
async def client():
    """Create test client."""
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def test_user_data():
    """Test user data."""
    return {
        "email": "test@example.com",
        "password": "testpassword123",
        "organization_name": "Test Company",
        "full_name": "Test User",
    }


class TestHealthEndpoints:
    """Test health check endpoints."""

    async def test_health_check(self, client):
        """Test basic health check."""
        response = await client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"

    async def test_ready_check(self, client):
        """Test readiness check."""
        response = await client.get("/ready")
        assert response.status_code == 200


class TestRegistration:
    """Test user registration."""

    @pytest.mark.asyncio
    async def test_register_success(self, client, test_user_data):
        """Test successful registration."""
        response = await client.post("/api/v1/register", json=test_user_data)
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == test_user_data["email"]
        assert "id" in data

    @pytest.mark.asyncio
    async def test_register_duplicate_email(self, client, test_user_data):
        """Test duplicate email registration fails."""
        # First registration
        await client.post("/api/v1/register", json=test_user_data)

        # Second should fail
        response = await client.post("/api/v1/register", json=test_user_data)
        assert response.status_code == 400


class TestLogin:
    """Test login flow."""

    @pytest.mark.asyncio
    async def test_login_success(self, client, test_user_data):
        """Test successful login."""
        # Register first
        await client.post("/api/v1/register", json=test_user_data)

        # Login
        response = await client.post(
            "/api/v1/token",
            data={
                "username": test_user_data["email"],
                "password": test_user_data["password"],
            },
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"

    @pytest.mark.asyncio
    async def test_login_wrong_password(self, client, test_user_data):
        """Test wrong password fails."""
        await client.post("/api/v1/register", json=test_user_data)

        response = await client.post(
            "/api/v1/token",
            data={
                "username": test_user_data["email"],
                "password": "wrongpassword",
            },
        )
        assert response.status_code == 401


class TestOrganizations:
    """Test organization endpoints."""

    @pytest.mark.asyncio
    async def test_get_my_organization(self, client, test_user_data):
        """Test getting current organization."""
        # Register and login
        await client.post("/api/v1/register", json=test_user_data)
        login = await client.post(
            "/api/v1/token",
            data={
                "username": test_user_data["email"],
                "password": test_user_data["password"],
            },
        )
        token = login.json()["access_token"]

        # Get organization
        response = await client.get(
            "/api/v1/organizations/me",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == test_user_data["organization_name"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])