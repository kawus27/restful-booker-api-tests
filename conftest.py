import pytest
import requests
from config import BASE_URL, ADMIN_CREDENTIALS

@pytest.fixture
def token():
    response = requests.post(f"{BASE_URL}/auth", json=ADMIN_CREDENTIALS)
    return response.json()["token"]