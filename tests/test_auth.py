import requests
BASE_URL = "https://restful-booker.herokuapp.com"

def test_token_creation():
    login = {"username": "admin", "password": "password123"}
    request = requests.post(f"{BASE_URL}/auth", json=login)
    assert request.status_code == 200
    answer = request.json()
    assert "token" in  answer