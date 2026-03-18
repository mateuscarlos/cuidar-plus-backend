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

        with patch('src.presentation.api.middlewares.auth_middleware.settings.FLASK_ENV', 'production'):
            response = client.get("/api/v1/providers/")
            if response.status_code == 200:
                pytest.fail("VULNERABLE: /api/v1/providers/ is accessible without authentication!")
            assert response.status_code == 401, f"Expected 401, got {response.status_code}"
