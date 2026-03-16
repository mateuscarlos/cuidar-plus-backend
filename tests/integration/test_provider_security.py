import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

def test_list_providers_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.v1.routes.provider_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        # Mock the repository call to return empty list
        mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
        mock_session.query.return_value.count.return_value = 0

        response = client.get("/api/v1/providers/")

        if response.status_code == 200:
            pytest.fail("VULNERABLE: /api/v1/providers/ is accessible without authentication!")

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_get_provider_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    provider_id = "123e4567-e89b-12d3-a456-426614174000"

    with patch("src.presentation.api.v1.routes.provider_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.get(f"/api/v1/providers/{provider_id}")

        if response.status_code != 401:
             pytest.fail(f"VULNERABLE: /api/v1/providers/{provider_id} does not require authentication! Status: {response.status_code}")
