from app import app
from unittest.mock import patch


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


def test_create_note():
    class FakeCursor:
        def execute(self, query, values):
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

    with patch("app.connect_db", return_value=FakeConnection()):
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
