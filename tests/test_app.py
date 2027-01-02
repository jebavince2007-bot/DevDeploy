from unittest.mock import patch
from app import app


class FakeCursor:
    def execute(self, query, values=None):
        pass

    def fetchone(self):
        return (1,)

    def close(self):
        pass


class FakeConnection:
    def cursor(self):
        return FakeCursor()

    def commit(self):
        pass

    def close(self):
        pass


# Test health check
def test_health():
    with patch(
        "app.connect_db",
        return_value=FakeConnection()
    ):
        client = app.test_client()
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


# Test home page
def test_home():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.json == {
        "message": "Welcome to DevDeploy - Week 4 Cloud Deployment"
    }


# Test empty note
def test_empty_note():
    client = app.test_client()

    response = client.post("/notes", json={})

    assert response.status_code == 400
    assert response.json == {
        "error": "Title is required"
    }


# Test note creation
def test_create_note():
    with patch(
        "app.connect_db",
        return_value=FakeConnection()
    ):
        client = app.test_client()

        response = client.post(
            "/notes",
            json={"title": "Test note"}
        )

    assert response.status_code == 201
    assert response.json == {
        "id": 1,
        "title": "Test note"
    }
