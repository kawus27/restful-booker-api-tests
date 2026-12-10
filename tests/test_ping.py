import requests

BASE_URL = "https://restful-booker.herokuapp.com"

def test_ping():
    ping = requests.get(f"{BASE_URL}/ping")
    assert ping.status_code == 201