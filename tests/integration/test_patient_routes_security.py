import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

@pytest.fixture
def app():
    app = create_app()
    app.config["TESTING"] = True
    return app

@pytest.fixture
def client(app):
    return app.test_client()

def test_list_patients_unauthenticated_access(client):
    with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db, \
         patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:

        # Force production environment to ensure auth is NOT bypassed
        mock_settings.FLASK_ENV = "production"

        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        # Mock the repository call to return empty list
        mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
        mock_session.query.return_value.count.return_value = 0

        response = client.get("/api/v1/patients/")

        # We expect 401 Unauthorized
        assert response.status_code == 401, f"VULNERABLE: /api/v1/patients/ is accessible without authentication! Status: {response.status_code}"

def test_create_patient_unauthenticated_access(client):
    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        # Force production environment to ensure auth is NOT bypassed
        mock_settings.FLASK_ENV = "production"

        # Empty body or whatever, it should fail auth first
        response = client.post("/api/v1/patients/", json={})
        assert response.status_code == 401, f"VULNERABLE: /api/v1/patients/ (POST) is accessible without authentication! Status: {response.status_code}"

def test_list_patients_by_caregiver_unauthenticated_access(client):
    caregiver_id = "123e4567-e89b-12d3-a456-426614174000"

    with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db, \
         patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:

        # Force production environment to ensure auth is NOT bypassed
        mock_settings.FLASK_ENV = "production"

        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        # Mock to prevent errors if auth passes
        mock_session.query.return_value.filter.return_value.all.return_value = []

        response = client.get(f"/api/v1/patients/caregiver/{caregiver_id}")
        assert response.status_code == 401, f"VULNERABLE: /api/v1/patients/caregiver/{caregiver_id} is accessible without authentication! Status: {response.status_code}"
