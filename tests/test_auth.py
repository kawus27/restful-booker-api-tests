import requests

BASE_URL = "https://restful-booker.herokuapp.com"

def test_token_creation():
    credentials = {"username": "admin", "password": "password123"}
    response = requests.post(f"{BASE_URL}/auth", json=credentials)
    assert response.status_code == 200
    answer = response.json()
    assert "token" in answer