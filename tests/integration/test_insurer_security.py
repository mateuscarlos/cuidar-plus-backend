import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

def test_list_insurers_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.v1.routes.insurer_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.get("/api/v1/insurers/")

        if response.status_code == 200:
            pytest.fail("VULNERABLE: /api/v1/insurers/ is accessible without authentication!")

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_create_insurer_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.v1.routes.insurer_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.post("/api/v1/insurers/", json={})

        if response.status_code != 401:
             pytest.fail(f"VULNERABLE: /api/v1/insurers/ (POST) does not require authentication! Status: {response.status_code}")
