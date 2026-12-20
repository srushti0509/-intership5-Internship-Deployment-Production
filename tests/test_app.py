
import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_add_task(client):
    response = client.post(
        "/add",
        data={"title": "Complete project"}
    )
    assert response.status_code == 302

def test_empty_title(client):
    response = client.post(
        "/add",
        data={"title": ""}
    )
    assert response.status_code == 302
