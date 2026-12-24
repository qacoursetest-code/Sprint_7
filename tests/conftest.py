import pytest
import requests

from constants import COURIER_URL
from helpers import delete_created_courier, generate_courier_data


@pytest.fixture
def courier_credentials():
    payload = generate_courier_data()
    response = requests.post(COURIER_URL, json=payload, timeout=10)
    assert response.status_code == 201

    credentials = {
        "login": payload["login"],
        "password": payload["password"],
    }

    try:
        yield credentials
    finally:
        delete_created_courier(payload)