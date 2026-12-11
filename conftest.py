import pytest
import requests
from config import BASE_URL, ADMIN_CREDENTIALS, HEADERS

@pytest.fixture
def token():
    response = requests.post(f"{BASE_URL}/auth", json=ADMIN_CREDENTIALS)
    return response.json()["token"]

@pytest.fixture
def booking_data():
    return {
        "firstname": "Jan",
        "lastname": "Testowy",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-12", "checkout": "2027-01-19"},
        "additionalneeds": "Breakfast"
    }

@pytest.fixture
def booking_id(booking_data, auth_headers):
    response = requests.post(f"{BASE_URL}/booking", json=booking_data, headers=HEADERS)
    new_id = response.json()["bookingid"]
    
    yield new_id
    requests.delete(f"{BASE_URL}/booking/{new_id}", headers=auth_headers)

@pytest.fixture
def auth_headers(token):
    return {
        "Accept": "application/json",
        "Cookie": f"token={token}"
    }