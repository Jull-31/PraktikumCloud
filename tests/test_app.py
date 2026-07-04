"""
Automated test sederhana untuk Item API.
Menguji endpoint health check dan operasi CRUD dasar.

Jalankan dengan:
    pytest tests/test_app.py
"""

import os
import sys

# Supaya "source-code" bisa di-import sebagai modul saat test dijalankan
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "source-code"))

import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 201
    assert response.get_json() == {"status": "healthy"}


def test_get_items_empty(client):
    response = client.get("/items")
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_create_item(client):
    response = client.post("/items", json={"name": "Buku"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Buku"
    assert "id" in data


def test_create_item_without_name(client):
    response = client.post("/items", json={})
    assert response.status_code == 400


def test_get_item_by_id(client):
    create_response = client.post("/items", json={"name": "Pensil"})
    item_id = create_response.get_json()["id"]

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.get_json()["name"] == "Pensil"


def test_get_item_not_found(client):
    response = client.get("/items/9999")
    assert response.status_code == 404
