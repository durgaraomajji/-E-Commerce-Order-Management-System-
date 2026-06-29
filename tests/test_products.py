from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_products():

    response = client.get("/api/v1/products/")

    assert response.status_code == 200


def test_create_product():

    response = client.post(
        "/api/v1/products/",
        json={
            "name": "Laptop",
            "description": "Dell Laptop",
            "price": 50000,
            "stock": 10,
            "category": "Electronics",
            "is_active": True
        }
    )

    assert response.status_code in [200, 201]