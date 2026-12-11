import requests
import pytest

BASE_URL = "https://restful-booker.herokuapp.com"

def test_token_creation():
    credentials = {"username": "admin", "password": "password123"}
    response = requests.post(f"{BASE_URL}/auth", json=credentials)
    assert response.status_code == 200
    answer = response.json()
    assert "token" in answer

def test_token_wrong_password_no_token():
    credentials = {"username": "admin", "password": "wrongpassword"}
    response = requests.post(f"{BASE_URL}/auth", json=credentials)
    answer = response.json()
    assert "token" not in answer

@pytest.mark.xfail(reason='API returns 200 instead of 401 for wrong credentials')
def test_token_wrong_password_returns_401():
    credentials = {"username": "admin", "password": "wrongpassword"}
    response = requests.post(f"{BASE_URL}/auth", json=credentials)
    assert response.status_code == 401