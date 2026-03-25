import pytest
from unittest.mock import MagicMock, patch
from src.main import create_app

def test_list_reports_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/api/v1/reports/")
    if response.status_code == 200:
        pytest.fail("VULNERABLE: /api/v1/reports/ is accessible without authentication!")
    assert response.status_code == 401

def test_get_summary_unauthenticated_access():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    with patch("src.presentation.api.v1.routes.reports_routes.get_db_context") as mock_db:
        mock_session = MagicMock()
        mock_db.return_value.__enter__.return_value = mock_session
        mock_session.query.return_value.first.return_value = (0, 0)

        response = client.get("/api/v1/reports/summary")
        if response.status_code == 200:
            pytest.fail("VULNERABLE: /api/v1/reports/summary is accessible without authentication!")
        assert response.status_code == 401
