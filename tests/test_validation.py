from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)



def test_valid_registration():

    email = f"validation_{uuid.uuid4()}@example.com"

    response = client.post(
        "/auth/register",
        json={
            "name": "Validation User",
            "email": email,
            "password": "validpassword123"
        }
    )

    assert response.status_code == 200


# test for invalid email
def test_invalid_email_registration():

    response = client.post(
        "/auth/register",
        json={
            "name": "Bad Email User",
            "email": "invalid-email-format",
            "password": "validpassword123"
        }
    )

    assert response.status_code == 422


# test for missing email
def test_missing_email():

    response = client.post(
        "/auth/register",
        json={
            "name": "Missing Email",
            "password": "validpassword123"
        }
    )

    assert response.status_code == 422


# test for invalid password
def test_invalid_password():

    response = client.post(
        "/auth/register",
        json={
            "name": "Bad Password User",
            "email": "badpassword@example.com",
            "password": ""
        }
    )

    assert response.status_code == 422 or response.status_code == 400


# test for valid user
def test_login_valid_user():

    response = client.post(
        "/auth/login",
        json={
            "email": "validationuser@example.com",
            "password": "validpassword123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


# test for wrong password
def test_login_invalid_password():

    response = client.post(
        "/auth/login",
        json={
            "email": "validationuser@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401 or response.status_code == 400


# access without token
def test_access_without_token():

    response = client.get("/expenses")

    assert response.status_code == 403


# test for invalid data
def test_invalid_expense_data():

    response = client.post(
        "/expenses",
        json={
            "amount": "invalid_amount",
            "category": "Food",
            "expense_date": "invalid-date"
        }
    )

    assert response.status_code == 403 or response.status_code == 422