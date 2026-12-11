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

def test_get_booking():
    new_booking = {
        "firstname": "Jan",
        "lastname":"Testowy",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-12", "checkout": "2027-01-19"},
        "additionalneeds": "Breakfast"
    }
    headers = {"Accept": "application/json"}
    
    create_response = requests.post(f"{BASE_URL}/booking", json=new_booking, headers=headers)
    body = create_response.json()
    booking_id = body["bookingid"]
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}", headers=headers)
    assert get_response.status_code == 200
    get_body = get_response.json()
    assert get_body["lastname"] == new_booking["lastname"]