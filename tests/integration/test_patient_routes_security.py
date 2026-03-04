"""Integration tests for patient routes security."""
from unittest.mock import patch
import pytest
from src.main import create_app
from src.infrastructure.database.session import Base, engine

@pytest.fixture(scope="module")
def app():
    """Create and configure a test Flask application."""
    app = create_app()
    app.config.update({
        "TESTING": True,
    })

    # Create tables
    Base.metadata.create_all(bind=engine)

    yield app

    # Drop tables
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def client(app):
    """A test client for the app."""
    return app.test_client()

@patch("src.presentation.api.middlewares.auth_middleware.settings")
def test_patient_routes_require_auth(mock_settings, client):
    """
    Test that all patient endpoints return 401 when accessed without a valid token.
    This ensures sensitive PII is protected.
    """
    # Important: Force production mode to ensure auth checks are active
    mock_settings.FLASK_ENV = "production"

    # Test endpoints
    endpoints = [
        ("GET", "/api/v1/patients/"),
        ("POST", "/api/v1/patients/"),
        ("GET", "/api/v1/patients/caregiver/00000000-0000-0000-0000-000000000000"),
    ]

    for method, url in endpoints:
        if method == "GET":
            response = client.get(url)
        else:
            # Send empty dict for POST to trigger auth middleware before validation
            response = client.post(url, json={})

        assert response.status_code == 401, f"Expected 401 for {method} {url}, got {response.status_code}"
        assert b"error" in response.data.lower()
