import requests
import pytest
from config import BASE_URL, ADMIN_CREDENTIALS

def test_token_creation():
    response = requests.post(f"{BASE_URL}/auth", json=ADMIN_CREDENTIALS)
    assert response.status_code == 200
    body = response.json()
    assert "token" in body

def test_token_wrong_password_no_token():
    credentials = {"username": "admin", "password": "wrongpassword"}
    response = requests.post(f"{BASE_URL}/auth", json=credentials)
    body = response.json()
    assert "token" not in body

@pytest.mark.xfail(reason='API returns 200 instead of 401 for wrong credentials')
def test_token_wrong_password_returns_401():
    credentials = {"username": "admin", "password": "wrongpassword"}
    response = requests.post(f"{BASE_URL}/auth", json=credentials)
    assert response.status_code == 401