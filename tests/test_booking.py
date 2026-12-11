import requests
import pytest
from config import BASE_URL, ADMIN_CREDENTIALS, HEADERS

def test_create_booking(booking_data):

    response = requests.post(f"{BASE_URL}/booking", json=booking_data, headers=HEADERS)
    assert response.status_code == 200
    body = response.json()
    assert "bookingid" in body
    assert body["booking"]["firstname"] == booking_data["firstname"]
    assert body["booking"]["lastname"] == booking_data["lastname"]
    assert body["booking"]["totalprice"] == booking_data["totalprice"]

def test_get_booking(booking_id, booking_data):
    
    create_response = requests.post(f"{BASE_URL}/booking", json=booking_data, headers=HEADERS)
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}", headers=HEADERS)
    assert get_response.status_code == 200
    get_body = get_response.json()
    assert get_body["lastname"] == booking_data["lastname"]