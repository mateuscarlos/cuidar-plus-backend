
import pytest
from src.main import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_root_html(client):
    """Test that the root endpoint returns HTML when requested."""
    resp = client.get("/", headers={"Accept": "text/html"})
    assert resp.status_code == 200
    assert "text/html" in resp.content_type
    content = resp.data.decode('utf-8')
    assert "<!DOCTYPE html>" in content
    assert "Cuidar Plus API" in content
    assert "v1" in content  # Version check

def test_root_json_default(client):
    """Test that the root endpoint returns JSON by default (no Accept header)."""
    resp = client.get("/")
    assert resp.status_code == 200
    assert "application/json" in resp.content_type
    data = resp.get_json()
    assert data["service"] == "Cuidar Plus API"
    assert "docs" in data

def test_root_json_explicit(client):
    """Test that the root endpoint returns JSON when explicitly requested."""
    resp = client.get("/", headers={"Accept": "application/json"})
    assert resp.status_code == 200
    assert "application/json" in resp.content_type
    data = resp.get_json()
    assert data["service"] == "Cuidar Plus API"

def test_root_json_wildcard(client):
    """Test that the root endpoint returns JSON for wildcard (*/*)."""
    resp = client.get("/", headers={"Accept": "*/*"})
    assert resp.status_code == 200
    assert "application/json" in resp.content_type

def test_dark_mode_css_present(client):
    """Test that the dark mode CSS media query and variables are present in the HTML."""
    resp = client.get("/", headers={"Accept": "text/html"})
    assert resp.status_code == 200
    content = resp.data.decode('utf-8')

    # Check for CSS variables extraction
    assert "--btn-bg: #1e6bb8;" in content
    assert "--btn-hover-bg: #185a9d;" in content
    assert "background-color: var(--btn-bg);" in content

    # Check for Dark Mode media query
    assert "@media (prefers-color-scheme: dark)" in content

    # Check for Dark Mode overrides
    assert "--bg-color: #121212;" in content
    assert "--card-bg: #1e1e1e;" in content
    assert "--text-color: #e0e0e0;" in content
    assert "--primary-color: #1a252f;" in content
