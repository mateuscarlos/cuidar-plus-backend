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

        response = client.get("/api/v1/inventory/")

        if response.status_code == 200:
            pytest.fail("VULNERABLE: /api/v1/inventory/ is accessible without authentication!")

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_list_inventory_by_patient_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    patient_id = "123e4567-e89b-12d3-a456-426614174000"

    with patch("src.presentation.api.v1.routes.inventory_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.get(f"/api/v1/inventory/patient/{patient_id}")

        if response.status_code != 401:
             pytest.fail(f"VULNERABLE: /api/v1/inventory/patient/{patient_id} does not require authentication! Status: {response.status_code}")
