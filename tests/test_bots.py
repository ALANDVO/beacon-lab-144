"""Pytest tests for beacon-lab-144 Bot Fleet API."""
import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    return TestClient(app)


def test_list_bots_initial(client):
    """GET /api/bots returns initial bot fleet."""
    response = client.get("/api/bots")
    assert response.status_code == 200
    bots = response.json()
    assert len(bots) == 2
    assert bots[0]["name"] == "orca-primary"
    assert bots[0]["subscription_tier"] == "pro"
    assert bots[1]["name"] == "orca-secondary"
    assert bots[1]["subscription_tier"] == "basic"


def test_create_bot(client):
    """POST /api/bots creates a new bot."""
    new_bot = {"name": "orca-test", "subscription_tier": "pro"}
    response = client.post("/api/bots", json=new_bot)
    assert response.status_code == 200
    created = response.json()
    assert created["name"] == "orca-test"
    assert created["subscription_tier"] == "pro"
    assert "id" in created
    assert created["status"] == "online"


def test_create_bot_returns_online(client):
    """Newly created bots start online."""
    response = client.post("/api/bots", json={"name": "orca-fresh", "subscription_tier": "basic"})
    assert response.status_code == 200
    bot = response.json()
    assert bot["status"] == "online"


def test_get_bot_by_id(client):
    """GET /api/bots/{bot_id} returns the correct bot."""
    response = client.get("/api/bots/bot-001")
    assert response.status_code == 200
    bot = response.json()
    assert bot["id"] == "bot-001"
    assert bot["name"] == "orca-primary"


def test_get_bot_not_found(client):
    """GET /api/bots/{bot_id} returns 404 for missing bot."""
    response = client.get("/api/bots/nonexistent-id")
    assert response.status_code == 404
    assert "Bot not found" in response.json()["detail"]

def test_patch_bot_status(client):
    """PATCH /api/bots/{bot_id}/status updates bot status via query parameter."""
    response = client.patch("/api/bots/bot-001/status?status=idle")
    assert response.status_code == 200
    updated = response.json()
    assert updated["status"] == "idle"
    assert updated["id"] == "bot-001"


def test_patch_bot_status_missing_status_returns_422(client):
    """PATCH /api/bots/{bot_id}/status without status returns 422."""
    response = client.patch("/api/bots/bot-001/status")
    assert response.status_code == 422
def test_patch_bot_status_404(client):
    """PATCH /api/bots/{bot_id}/status returns 404 for missing bot."""
    response = client.patch("/api/bots/nonexistent/status?status=idle")
    assert response.status_code == 404
    assert "Bot not found" in response.json()["detail"]
