import requests
import pytest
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

@pytest.mark.parametrize("missing_field", [
    pytest.param("firstname", id="no_firstname",
                 marks=pytest.mark.xfail(reason="API returns 500 instead of 400 for missing field")),
    pytest.param("lastname", id="no_lastname",
                 marks=pytest.mark.xfail(reason="API returns 500 instead of 400 for missing field")),
    pytest.param("totalprice", id="no_totalprice",
                 marks=pytest.mark.xfail(reason="API returns 500 instead of 400 for missing field")),
    pytest.param("depositpaid", id="no_depositpaid",
                 marks=pytest.mark.xfail(reason="API returns 500 instead of 400 for missing field")),
    pytest.param("bookingdates", id="no_bookingdates",
                 marks=pytest.mark.xfail(reason="API returns 500 instead of 400 for missing field"))
])
def test_create_booking_missing_field(booking_data, missing_field):
    del booking_data[missing_field]
    response = requests.post(f"{BASE_URL}/booking", json=booking_data, headers=HEADERS)
    assert response.status_code == 400