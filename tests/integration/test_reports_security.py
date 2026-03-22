import pytest
from src.main import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_reports_endpoints_require_auth(client):
    endpoints = [
        "/api/v1/reports/",
        "/api/v1/reports/summary",
        "/api/v1/reports/summary/start-date/2023-01-01T00:00:00Z/end-date/2023-12-31T23:59:59Z"
    ]

    for endpoint in endpoints:
        response = client.get(endpoint)
        assert response.status_code == 401, f"Expected 401 for {endpoint}, got {response.status_code}"
