import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app
from src.application.use_cases.users.create_user import CreateUserOutput
from uuid import uuid4

def test_list_users_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    app.config["DEBUG"] = False

    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings, \
         patch("src.presentation.api.v1.routes.user_routes.get_db_context") as mock_db:

        # Ensure we are in production mode to prevent auth bypass
        mock_settings.FLASK_ENV = "production"

        client = app.test_client()
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        # Mock the repository call to return empty list
        mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
        mock_session.query.return_value.count.return_value = 0

        response = client.get("/api/v1/users/")

        if response.status_code == 200:
            pytest.fail("VULNERABLE: /api/v1/users/ is accessible without authentication!")

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_get_user_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    app.config["DEBUG"] = False

    user_id = "123e4567-e89b-12d3-a456-426614174000"

    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings, \
         patch("src.presentation.api.v1.routes.user_routes.get_db_context") as mock_db:

        # Ensure we are in production mode to prevent auth bypass
        mock_settings.FLASK_ENV = "production"

        client = app.test_client()
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session

        response = client.get(f"/api/v1/users/{user_id}")

        if response.status_code == 200:
             pytest.fail(f"VULNERABLE: /api/v1/users/{user_id} does not require authentication! Status: {response.status_code}")

        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_create_user_unauthenticated_access():
    """
    Test that creating a user requires authentication and admin role.
    This test is expected to FAIL if the endpoint is vulnerable (returns 201).
    """
    app = create_app()
    app.config["TESTING"] = True
    # Ensure we are not in development mode to avoid auth bypass
    app.config["DEBUG"] = False

    # We also need to patch the settings to ensure FLASK_ENV is not 'development'
    # because the auth middleware checks settings.FLASK_ENV directly
    with patch("src.presentation.api.middlewares.auth_middleware.settings") as mock_settings:
        mock_settings.FLASK_ENV = "production"

        client = app.test_client()

        payload = {
            "email": "hacker@example.com",
            "password": "password123",
            "full_name": "Hacker User",
            "role": "admin"
        }

        # Mock the database context and use case to prevent actual DB writes
        # and to simulate a successful creation if the auth check is bypassed
        with patch("src.presentation.api.v1.routes.user_routes.get_db_context"), \
             patch("src.presentation.api.v1.routes.user_routes.SQLAlchemyUserRepository"), \
             patch("src.presentation.api.v1.routes.user_routes.PasswordHasher"), \
             patch("src.presentation.api.v1.routes.user_routes.CreateUserUseCase") as mock_use_case_cls:

            # Setup the mock use case to return a successful output
            mock_use_case = mock_use_case_cls.return_value
            mock_use_case.execute.return_value = CreateUserOutput(
                id=uuid4(),
                email=payload["email"],
                full_name=payload["full_name"],
                role=payload["role"],
                is_active=True
            )

            response = client.post("/api/v1/users/", json=payload)

            # If the endpoint is vulnerable, it will return 201 Created
            if response.status_code == 201:
                pytest.fail("VULNERABLE: /api/v1/users/ (POST) is accessible without authentication!")

            # We expect 401 Unauthorized (or 403 Forbidden if we had a token but wrong role)
            assert response.status_code == 401, f"Expected 401, got {response.status_code}. Response: {response.json}"
