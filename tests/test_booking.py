import requests
import pytest
from config import BASE_URL, ADMIN_CREDENTIALS

def test_create_booking():
    new_booking = {
        "firstname": "Jan",
        "lastname":"Testowy",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-12", "checkout": "2027-01-19"},
        "additionalneeds": "Breakfast"
    }
    headers = {"Accept": "application/json"}

    response = requests.post(f"{BASE_URL}/booking", json=new_booking, headers=headers)
    assert response.status_code == 200
    body = response.json()
    assert "bookingid" in body
    assert body["booking"]["firstname"] == new_booking["firstname"]
    assert body["booking"]["lastname"] == new_booking["lastname"]
    assert body["booking"]["totalprice"] == new_booking["totalprice"]
