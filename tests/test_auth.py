from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_register():

    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "John",
            "email": "john@example.com",
            "password": "123456",
            "role": "Customer"
        }
    )

    assert response.status_code in [200, 201]


def test_login():

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "john@example.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data