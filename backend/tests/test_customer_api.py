from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_customer_valid():
    response = client.post(
        "/customers/",
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "company": "Example GmbH"
        }
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Alice",
        "email": "alice@example.com",
        "company": "Example GmbH",
        "is_active": True
    }


def test_create_customer_invalid_email():
    response = client.post(
        "/customers/",
        json={
            "name": "Bob",
            "email": "not-an-email",
            "company": "Example GmbH"
        }
    )

    assert response.status_code == 422


def test_create_customer_without_company():
    response = client.post(
        "/customers/",
        json={
            "name": "Cynthia",
            "email": "cynthia@example.com"
        }
    )

    assert response.status_code == 200
    assert response.json()["company"] is None
