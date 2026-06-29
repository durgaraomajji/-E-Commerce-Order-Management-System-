from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_place_order():

    response = client.post(
        "/api/v1/orders/"
    )

    assert response.status_code in [200, 201]


def test_get_orders():

    response = client.get(
        "/api/v1/orders/"
    )

    assert response.status_code == 200