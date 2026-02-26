import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

def test_list_patients_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"

        with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
            mock_session = MagicMock()
            mock_db.return_value.__enter__.return_value = mock_session

            # Mock the repository call to return empty list
            mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
            mock_session.query.return_value.count.return_value = 0

            response = client.get("/api/v1/patients/")

            if response.status_code == 401:
                pass
            else:
                pytest.fail(f"VULNERABLE: Expected 401 Unauthorized, but got {response.status_code}")

def test_create_patient_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"

        data = {
            "caregiver_id": "123e4567-e89b-12d3-a456-426614174000",
            "full_name": "Maria Silva",
            "cpf": "123.456.789-00",
            "date_of_birth": "1950-05-15",
            "gender": "F",
            "address": "Rua Example, 123",
            "phone": "(11) 98765-4321",
            "emergency_contact": "João Silva",
            "emergency_phone": "(11) 91234-5678"
        }

        response = client.post("/api/v1/patients/", json=data)

        if response.status_code == 401:
            pass
        else:
            pytest.fail(f"VULNERABLE: Expected 401 Unauthorized, but got {response.status_code}")

def test_list_patients_authenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"

        with patch("src.presentation.api.v1.routes.patient_routes.get_db_context") as mock_db:
            mock_session = MagicMock()
            mock_db.return_value.__enter__.return_value = mock_session

            # Mock DB
            mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
            mock_session.query.return_value.count.return_value = 0

            # Mock JWT Handler
            with patch("src.presentation.api.middlewares.auth_middleware.JWTHandler") as MockJWTHandler:
                mock_jwt_instance = MockJWTHandler.return_value
                mock_jwt_instance.decode_token.return_value = {
                    "sub": "123e4567-e89b-12d3-a456-426614174000",
                    "email": "test@example.com",
                    "role": "caregiver",
                    "type": "access"
                }

                headers = {"Authorization": "Bearer valid_token"}
                response = client.get("/api/v1/patients/", headers=headers)

                assert response.status_code == 200, f"Expected 200 OK, got {response.status_code}"
                assert response.json["pagination"]["total"] == 0
