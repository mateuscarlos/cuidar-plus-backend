import pytest
from src.main import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_list_providers_requires_auth(client):
    """
    Test that list_providers requires authentication.
    """
    response = client.get("/api/v1/providers/")
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_get_provider_requires_auth(client):
    """
    Test that get_provider requires authentication.
    """
    # Use a dummy UUID
    response = client.get("/api/v1/providers/123e4567-e89b-12d3-a456-426614174000")
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_list_reports_requires_auth(client):
    """
    Test that list_reports requires authentication.
    """
    response = client.get("/api/v1/reports/")
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_get_summary_requires_auth(client):
    """
    Test that get_summary requires authentication.
    """
    response = client.get("/api/v1/reports/summary")
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_get_summary_by_period_requires_auth(client):
    """
    Test that get_summary_by_period requires authentication.
    """
    response = client.get("/api/v1/reports/summary/start-date/2023-01-01T00:00:00Z/end-date/2023-12-31T23:59:59Z")
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"
