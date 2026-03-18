import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

def test_list_inventory_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.v1.routes.inventory_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
        mock_session.query.return_value.count.return_value = 0

        with patch('src.presentation.api.middlewares.auth_middleware.settings.FLASK_ENV', 'production'):
            response = client.get("/api/v1/inventory/")
            if response.status_code == 200:
                pytest.fail("VULNERABLE: /api/v1/inventory/ is accessible without authentication!")
            assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_list_inventory_by_patient_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.v1.routes.inventory_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        with patch('src.presentation.api.middlewares.auth_middleware.settings.FLASK_ENV', 'production'):
            response = client.get("/api/v1/inventory/patient/123e4567-e89b-12d3-a456-426614174000")
            if response.status_code == 200:
                pytest.fail("VULNERABLE: /api/v1/inventory/patient/<id> is accessible without authentication!")
            assert response.status_code == 401, f"Expected 401, got {response.status_code}"
