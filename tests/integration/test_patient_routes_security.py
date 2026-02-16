import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    # Ensure FLASK_ENV is production-like for auth checks in tests
    # However, create_app reads from settings, which are cached.
    # We rely on the fact that we can patch settings if needed,
    # or that the test environment setup handles it.
    # But since we saw the repro script needed env vars, let's see how pytest runs.
    # Typically pytest runs with whatever env is set.
    return app.test_client()

def test_list_patients_unauthenticated_access():
    """Test that listing patients requires authentication."""
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    # We need to ensure we are testing against a configuration that requires auth
    # If the default config is 'development', auth might be bypassed.
    # We should patch the settings used by auth_middleware.
    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"

        with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
            mock_session = MagicMock()
            mock_db.return_value.__enter__.return_value = mock_session

            # Mock the repository call to return empty list
            mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
            mock_session.query.return_value.count.return_value = 0

            response = client.get("/api/v1/patients/")

            assert response.status_code == 401, f"Expected 401, got {response.status_code}. Endpoint should be protected."

def test_create_patient_unauthenticated_access():
    """Test that creating a patient requires authentication."""
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"

        with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
            mock_session = MagicMock()
            mock_db.return_value.__enter__.return_value = mock_session

            data = {
                "caregiver_id": "123e4567-e89b-12d3-a456-426614174000",
                "full_name": "Test Patient",
                "cpf": "123.456.789-00",
                "date_of_birth": "1950-01-01",
                "gender": "M",
                "address": "Test St",
                "phone": "1234567890",
                "emergency_contact": "Emergency",
                "emergency_phone": "0987654321"
            }

            response = client.post("/api/v1/patients/", json=data)

            assert response.status_code == 401, f"Expected 401, got {response.status_code}. Endpoint should be protected."

def test_list_patients_by_caregiver_unauthenticated_access():
    """Test that listing patients by caregiver requires authentication."""
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    caregiver_id = "123e4567-e89b-12d3-a456-426614174000"

    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"

        with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
            mock_session = MagicMock()
            mock_db.return_value.__enter__.return_value = mock_session

            response = client.get(f"/api/v1/patients/caregiver/{caregiver_id}")

            assert response.status_code == 401, f"Expected 401, got {response.status_code}. Endpoint should be protected."
