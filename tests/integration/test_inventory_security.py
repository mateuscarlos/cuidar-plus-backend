import unittest
from unittest.mock import MagicMock, patch

from flask import Flask

from src.presentation.api.v1.routes.inventory_routes import inventory_bp


class TestInventorySecurity(unittest.TestCase):
    def setUp(self):
        # Create a Flask app and register the blueprint
        self.app = Flask(__name__)
        self.app.register_blueprint(inventory_bp)
        self.client = self.app.test_client()

    @patch('src.presentation.api.middlewares.auth_middleware.settings')
    @patch('src.presentation.api.v1.routes.inventory_routes.get_db_context')
    def test_list_inventory_no_auth(self, mock_db_context, mock_settings):
        """Test accessing inventory list without authentication."""
        # Ensure we are not in development mode
        mock_settings.FLASK_ENV = "production"

        # Mock DB context
        mock_session = MagicMock()
        mock_db_context.return_value.__enter__.return_value = mock_session
        mock_session.query.return_value.offset.return_value.limit.return_value.all.return_value = []
        mock_session.query.return_value.count.return_value = 0

        # Attempt to access the endpoint without Authorization header
        response = self.client.get('/api/v1/inventory/')

        # Expect 401 Unauthorized
        self.assertEqual(
            response.status_code, 401, "Expected 401 Unauthorized for unauthenticated access"
        )

    @patch('src.presentation.api.middlewares.auth_middleware.settings')
    @patch('src.presentation.api.v1.routes.inventory_routes.get_db_context')
    def test_list_inventory_by_patient_no_auth(self, mock_db_context, mock_settings):
        """Test accessing patient inventory list without authentication."""
        mock_settings.FLASK_ENV = "production"

        mock_session = MagicMock()
        mock_db_context.return_value.__enter__.return_value = mock_session
        mock_session.query.return_value.filter.return_value.all.return_value = []

        # Use a valid UUID format
        patient_id = "123e4567-e89b-12d3-a456-426614174000"
        response = self.client.get(f'/api/v1/inventory/patient/{patient_id}')

        self.assertEqual(
            response.status_code, 401, "Expected 401 Unauthorized for unauthenticated access"
        )

    @patch('src.presentation.api.middlewares.auth_middleware.settings')
    @patch('src.presentation.api.v1.routes.inventory_routes.get_db_context')
    @patch('src.presentation.api.middlewares.auth_middleware.JWTHandler')
    def test_list_inventory_authorized(self, mock_jwt_handler_cls, mock_db_context, mock_settings):
        """Test accessing inventory list with valid authentication."""
        mock_settings.FLASK_ENV = "production"

        # Mock DB
        mock_session = MagicMock()
        mock_db_context.return_value.__enter__.return_value = mock_session

        # Mock data
        mock_medication = MagicMock()
        mock_medication.id = "123"
        mock_medication.patient_id = "456"
        mock_medication.name = "Aspirin"
        mock_medication.dosage = "100mg"
        mock_medication.frequency = "Daily"
        mock_medication.start_date.isoformat.return_value = "2023-01-01"
        mock_medication.end_date = None
        mock_medication.is_active = True

        query = mock_session.query.return_value
        query.offset.return_value.limit.return_value.all.return_value = [mock_medication]
        mock_session.query.return_value.count.return_value = 1

        # Mock JWT validation
        mock_jwt_handler = mock_jwt_handler_cls.return_value
        mock_jwt_handler.decode_token.return_value = {
            "sub": "user-123",
            "email": "test@example.com",
            "role": "caregiver",
            "type": "access"
        }

        # Request with auth header
        headers = {"Authorization": "Bearer valid-token"}
        response = self.client.get('/api/v1/inventory/', headers=headers)

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data["data"]), 1)
        self.assertEqual(data["data"][0]["name"], "Aspirin")
