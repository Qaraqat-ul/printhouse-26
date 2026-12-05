from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["variant"] == 26


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_orders():
    response = client.get("/orders")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_order():
    response = client.post("/orders", json={
        "customer": "Test Customer",
        "product": "Poster",
        "quantity": 100,
        "paper_type": "Matte",
        "paper_format": "A3",
        "price": 5000
    })
    assert response.status_code == 201
    order_id = response.json()["id"]

    try:
        assert response.json()["quantity"] == 100

        response = client.patch(
            f"/orders/{order_id}/status",
            json={"status": "Completed"}
        )
        assert response.status_code == 200
        assert response.json()["status"] == "Completed"
    finally:
        client.delete(f"/orders/{order_id}")


def test_invalid_quantity():
    response = client.post("/orders", json={
        "customer": "Test",
        "product": "Poster",
        "quantity": -10,
        "paper_type": "Matte",
        "paper_format": "A3",
        "price": 5000
    })
    assert response.status_code == 422


def test_invalid_status():
    response = client.patch(
        "/orders/1/status",
        json={"status": "Wrong"}
    )
    assert response.status_code == 422
