import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from server.app import app

def test_get_inventory():
    client = app.test_client()
    response = client.get("/inventory")
    assert response.status_code == 200

def test_get_one_item():
    client = app.test_client()
    response = client.get("/inventory/1")
    assert response.status_code == 200

def test_add_item():
    client = app.test_client()
    response = client.post(
        "/inventory",
        json={
            "barcode": "123",
            "product_name": "Test Product",
            "brand": "Test Brand",
            "price": 1.99,
            "stock": 5
        }
    )
    assert response.status_code == 201

def test_delete_item():
    client = app.test_client()
    response = client.delete(
        "/inventory/1"
    )

    assert response.status_code in [200, 404]