from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_returns_request_id():
    response = client.get("/")

    assert response.status_code == 200
    request_id = response.headers.get("X-Request-ID")
    assert request_id is not None
    UUID(request_id)


def test_register_valid_user():
    response = client.post(
        "/users/register",
        json={
            "username": "test_user",
            "age": 25,
            "email": "test@example.com",
            "password": "testpass123!",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "username": "test_user",
        "email": "test@example.com",
    }


def test_register_invalid_user_returns_problem_details():
    response = client.post(
        "/users/register",
        json={
            "username": "ab",
            "age": 18,
            "email": "not-an-email",
            "password": "123",
        },
    )

    assert response.status_code == 422
    assert response.headers["content-type"].startswith(
        "application/problem+json"
    )

    body = response.json()
    assert body["status"] == 422
    assert body["type"]
    assert body["title"]
    assert body["detail"]
    assert body["instance"]
    assert body["errors"]

    for error in body["errors"]:
        assert "field" in error
        assert "message" in error
        assert "code" in error
