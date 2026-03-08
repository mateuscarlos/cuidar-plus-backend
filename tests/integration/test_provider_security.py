import pytest
from src.main import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_list_providers_requires_auth(client):
    response = client.get("/api/v1/providers/")
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_get_provider_requires_auth(client):
    response = client.get("/api/v1/providers/123e4567-e89b-12d3-a456-426614174000")
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"
