from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def get_token():
    response = client.post(
        "/auth/login",
        json={
            "email": "testuser@example.com",
            "password": "123456"
        }
    )
    return response.json()["access_token"]


def test_create_expense():

    token = get_token()

    response = client.post(
        "/expenses",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "amount": 500,
            "category": "Food",
            "description": "Dinner",
            "expense_date": "2026-03-20"
        }
    )

    assert response.status_code == 200