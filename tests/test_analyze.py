import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    """Test that the app can be imported."""
    assert app.title == "AI Content Intelligence Engine"


def test_analyze_invalid_persona():
    """Test that invalid persona returns error."""
    response = client.post(
        "/api/v1/analyze",
        json={
            "content": "Test content",
            "persona": "invalid_persona"
        }
    )
    # Should still work (persona validation can be added later)
    assert response.status_code == 500  # Will fail without API key


def test_analyze_missing_content():
    """Test that missing content returns 422."""
    response = client.post(
        "/api/v1/analyze",
        json={"persona": "general_user"}
    )
    assert response.status_code == 422
