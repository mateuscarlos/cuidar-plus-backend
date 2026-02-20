import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

@patch('src.presentation.api.middlewares.auth_middleware.settings')
def test_list_patients_unauthenticated_access(mock_settings):
    """Test that listing patients requires authentication in production."""
    # Force production mode to ensure auth is checked
    mock_settings.FLASK_ENV = "production"

    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.get("/api/v1/patients/")

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

@patch('src.presentation.api.middlewares.auth_middleware.settings')
def test_create_patient_unauthenticated_access(mock_settings):
    """Test that creating a patient requires authentication in production."""
    mock_settings.FLASK_ENV = "production"

    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    data = {
        "caregiver_id": "00000000-0000-0000-0000-000000000000",
        "full_name": "Test Patient",
        "cpf": "123.456.789-00",
        "date_of_birth": "1950-01-01",
        "gender": "M",
        "address": "Test Address",
        "phone": "1234567890",
        "emergency_contact": "Emergency",
        "emergency_phone": "0987654321"
    }

    with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.post("/api/v1/patients/", json=data)

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

@patch('src.presentation.api.middlewares.auth_middleware.settings')
def test_list_patients_by_caregiver_unauthenticated_access(mock_settings):
    """Test that listing patients by caregiver requires authentication in production."""
    mock_settings.FLASK_ENV = "production"

    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    caregiver_id = "00000000-0000-0000-0000-000000000000"

    with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.get(f"/api/v1/patients/caregiver/{caregiver_id}")

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
