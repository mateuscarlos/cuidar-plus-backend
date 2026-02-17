import pytest
from unittest.mock import patch
from src.main import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_list_users_requires_auth(client):
    """
    Test that list_users requires authentication.
    """
    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"
        response = client.get("/api/v1/users/")
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_get_user_requires_auth(client):
    """
    Test that get_user requires authentication.
    """
    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"
        # Use a dummy UUID
        response = client.get("/api/v1/users/123e4567-e89b-12d3-a456-426614174000")
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
