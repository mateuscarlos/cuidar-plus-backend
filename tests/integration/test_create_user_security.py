from unittest.mock import MagicMock, patch

import pytest

from src.main import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()

def test_create_user_unauthenticated_access(client):
    payload = {
        "email": "hacker@example.com",
        "password": "password123",
        "full_name": "Hacker",
        "role": "admin"
    }

    # We don't even need to mock DB here because auth middleware should block it before DB access
    # But just in case
    with patch("src.presentation.api.v1.routes.user_routes.get_db_context"):
        response = client.post("/api/v1/users/", json=payload)

        # Should be 401 Unauthorized
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_create_user_unauthorized_role(client):
    # Authenticated as 'caregiver', trying to create 'admin'
    payload = {
        "email": "newadmin@example.com",
        "password": "password123",
        "full_name": "New Admin",
        "role": "admin"
    }

    # Mock JWT decoding to simulate authenticated user with 'caregiver' role
    with patch(
        "src.presentation.api.middlewares.auth_middleware.JWTHandler"
    ) as mock_jwt_handler_cls, patch(
        "src.presentation.api.v1.routes.user_routes.get_db_context"
    ):

        mock_jwt = mock_jwt_handler_cls.return_value
        mock_jwt.decode_token.return_value = {
            "sub": "user-id",
            "email": "caregiver@example.com",
            "role": "caregiver",
            "type": "access"
        }

        headers = {"Authorization": "Bearer valid_token"}
        response = client.post("/api/v1/users/", json=payload, headers=headers)

        # Should be 403 Forbidden because caregiver cannot create users
        assert response.status_code == 403, f"Expected 403, got {response.status_code}"

def test_create_user_authorized_admin(client):
    # Authenticated as 'admin', creating a new user
    payload = {
        "email": "newuser@example.com",
        "password": "password123",
        "full_name": "New User",
        "role": "caregiver"
    }

    with patch(
        "src.presentation.api.middlewares.auth_middleware.JWTHandler"
    ) as mock_jwt_handler_cls, patch(
        "src.presentation.api.v1.routes.user_routes.get_db_context"
    ) as mock_db, patch(
        "src.presentation.api.v1.routes.user_routes.SQLAlchemyUserRepository"
    ), patch(
        "src.presentation.api.v1.routes.user_routes.PasswordHasher"
    ), patch(
        "src.presentation.api.v1.routes.user_routes.CreateUserUseCase"
    ) as mock_use_case_cls:

        # Mock Auth
        mock_jwt = mock_jwt_handler_cls.return_value
        mock_jwt.decode_token.return_value = {
            "sub": "admin-id",
            "email": "admin@example.com",
            "role": "admin",
            "type": "access"
        }

        # Mock Use Case
        mock_output = MagicMock()
        mock_output.id = "new-id"
        mock_output.email = payload["email"]
        mock_output.full_name = payload["full_name"]
        mock_output.role = payload["role"]
        mock_output.is_active = True
        mock_use_case_cls.return_value.execute.return_value = mock_output

        mock_db.return_value.__enter__.return_value = MagicMock()

        headers = {"Authorization": "Bearer valid_token"}
        response = client.post("/api/v1/users/", json=payload, headers=headers)

        # Should be 201 Created
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
