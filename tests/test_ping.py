import requests
from config import BASE_URL

def test_ping():
    ping = requests.get(f"{BASE_URL}/ping")
    assert ping.status_code == 201