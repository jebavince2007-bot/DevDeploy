
from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json == {
        "message": "Welcome to DevDeploy Project"
    }


def test_empty_note():
    client = app.test_client()
    response = client.post("/notes", json={})

    assert response.status_code == 400
    assert response.json == {"error": "Title is required"}


def test_intentional_failure():
    assert 1 == 2
