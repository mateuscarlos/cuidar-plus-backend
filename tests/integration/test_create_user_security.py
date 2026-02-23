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

@pytest.fixture
def mock_settings():
    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"
        mock_settings.JWT_SECRET_KEY = "test_secret"
        mock_settings.JWT_ALGORITHM = "HS256"
        yield mock_settings

@pytest.fixture
def mock_db():
    with patch("src.presentation.api.v1.routes.user_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session
        yield mock_db

def test_create_user_unauthenticated_access_denied(client, mock_settings):
    """
    Test that unauthenticated access returns 401.
    """
    payload = {
        "email": "newadmin@example.com",
        "password": "password123",
        "full_name": "Hacker Admin",
        "role": "admin"
    }

    response = client.post("/api/v1/users/", json=payload)
    assert response.status_code == 401

def test_create_user_unauthorized_role_denied(client, mock_settings):
    """
    Test that authenticated user with wrong role returns 403.
    """
    # Mock JWT handler to return a valid token payload but with 'caregiver' role
    with patch("src.presentation.api.middlewares.auth_middleware.JWTHandler") as MockJWTHandler:
        mock_jwt_instance = MockJWTHandler.return_value
        mock_jwt_instance.decode_token.return_value = {
            "sub": "123",
            "email": "caregiver@example.com",
            "role": "caregiver",
            "type": "access"
        }

        headers = {"Authorization": "Bearer valid_token"}
        payload = {
            "email": "newuser@example.com",
            "password": "password123",
            "full_name": "New User",
            "role": "caregiver"
        }

        response = client.post("/api/v1/users/", json=payload, headers=headers)
        assert response.status_code == 403

def test_create_user_authorized_admin_allowed(client, mock_settings, mock_db):
    """
    Test that authenticated admin can create user.
    """
    # Mock JWT handler for admin role
    with patch("src.presentation.api.middlewares.auth_middleware.JWTHandler") as MockJWTHandler:
        mock_jwt_instance = MockJWTHandler.return_value
        mock_jwt_instance.decode_token.return_value = {
            "sub": "admin_id",
            "email": "admin@example.com",
            "role": "admin",
            "type": "access"
        }

        # Patch internals to ensure success
        with patch("src.presentation.api.v1.routes.user_routes.SQLAlchemyUserRepository"), \
             patch("src.presentation.api.v1.routes.user_routes.PasswordHasher"), \
             patch("src.presentation.api.v1.routes.user_routes.CreateUserUseCase") as MockUseCase:

            mock_use_case_instance = MockUseCase.return_value
            # Setup return value for execute
            mock_output = MagicMock()
            mock_output.id = "new_user_id"
            mock_output.email = "newuser@example.com"
            mock_output.full_name = "New User"
            mock_output.role = "caregiver"
            mock_output.is_active = True
            mock_use_case_instance.execute.return_value = mock_output

            headers = {"Authorization": "Bearer admin_token"}
            payload = {
                "email": "newuser@example.com",
                "password": "password123",
                "full_name": "New User",
                "role": "caregiver"
            }

            response = client.post("/api/v1/users/", json=payload, headers=headers)
            assert response.status_code == 201
            assert response.json["email"] == "newuser@example.com"
