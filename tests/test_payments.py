from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_make_payment():

    response = client.post(
        "/api/v1/payments/1",
        json={
            "payment_method": "UPI",
            "amount": 50000
        }
    )

    assert response.status_code in [200, 201]


def test_get_payment():

    response = client.get(
        "/api/v1/payments/1"
    )

    assert response.status_code == 200