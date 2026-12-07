from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_items():
    response = client.get("/items")
    assert response.status_code == 200
    assert len(response.json()["items"]) == 5


def test_get_item():
    response = client.get("/items/3")
    assert response.status_code == 200
    assert response.json()["name"] == "Notebook"


def test_search_items():
    response = client.get("/items/search", params={"q": "mug"})
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 2
    assert body["average_price"] == 12.5


def test_create_order_with_discount():
    response = client.post("/orders", json={"item_id": 3, "quantity": 2, "discount_code": "WELCOME10"})
    assert response.status_code == 201
    assert response.json()["total"] == 10.8


def test_create_order_unknown_item():
    response = client.post("/orders", json={"item_id": 999, "quantity": 1, "discount_code": "WELCOME10"})
    assert response.status_code == 404


def test_get_order():
    created = client.post("/orders", json={"item_id": 1, "quantity": 1, "discount_code": "STAFF25"}).json()
    response = client.get(f"/orders/{created['id']}")
    assert response.status_code == 200
    assert response.json()["total"] == 9.38


def test_get_missing_order():
    response = client.get("/orders/9999")
    assert response.status_code == 404
