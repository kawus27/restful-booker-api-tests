import requests
from config import BASE_URL, HEADERS

def test_create_booking(booking_data):
    response = requests.post(f"{BASE_URL}/booking", json=booking_data, headers=HEADERS)
    assert response.status_code == 200
    body = response.json()
    assert "bookingid" in body
    assert body["booking"]["firstname"] == booking_data["firstname"]
    assert body["booking"]["lastname"] == booking_data["lastname"]
    assert body["booking"]["totalprice"] == booking_data["totalprice"]

def test_get_booking(booking_id, booking_data):
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}", headers=HEADERS)
    assert get_response.status_code == 200
    get_body = get_response.json()
    assert get_body["lastname"] == booking_data["lastname"]

def test_update_booking(booking_id, booking_data, auth_headers):
    booking_data["firstname"] = "Adam"
    response = requests.put(f"{BASE_URL}/booking/{booking_id}", json=booking_data, headers=auth_headers)
    assert response.status_code == 200
    body = response.json()
    assert body["firstname"] == "Adam"

def test_delete_booking(booking_id, auth_headers):
    response = requests.delete(f"{BASE_URL}/booking/{booking_id}", headers=auth_headers)
    assert response.status_code == 201
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}", headers=HEADERS)
    assert get_response.status_code == 404

def test_delete_booking_without_token(booking_id):
    response = requests.delete(f"{BASE_URL}/booking/{booking_id}", headers=HEADERS)
    assert response.status_code == 403
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}", headers=HEADERS)
    assert get_response.status_code == 200