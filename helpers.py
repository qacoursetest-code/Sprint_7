import random
import string
import requests

from constants import COURIER_LOGIN_URL, COURIER_URL, ORDER_CANCEL_URL



def generate_random_string(length):
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for i in range(length))


def generate_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }


def delete_created_courier(courier_data):
    credentials = {
        "login": courier_data["login"],
        "password": courier_data["password"],
    }

    login_response = requests.post(COURIER_LOGIN_URL, json=credentials, timeout=10)
    assert login_response.status_code == 200, "Не удалось войти для удаления курьера"

    courier_id = login_response.json()["id"]

    delete_response = requests.delete(f"{COURIER_URL}/{courier_id}", timeout=10)
    assert delete_response.status_code == 200, "Не удалось удалить тестового курьера"


def order_data():
    return {
        "firstName": "Какаши",
        "lastName": "Хатаке",
        "address": "Konoha, 12 apt.",
        "metroStation": 4,
        "phone": "+7 900 123 45 67",
        "rentTime": 4,
        "deliveryDate": "2077-01-15",
        "comment": "Chidoryyyyy!",
    }


def cancel_order(track):
    # На тестовом стенде track передаётся в параметрах URL.
    response = requests.put(ORDER_CANCEL_URL, params={"track": track}, timeout=10)

    assert response.status_code == 200
    assert response.json() == {"ok": True}, "Не удалось отменить заказ"
