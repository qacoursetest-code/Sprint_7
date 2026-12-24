import allure
import requests
import pytest

from constants import COURIER_URL
from helpers import delete_created_courier, generate_courier_data


class TestCourierCreate:

    @allure.title("Создание курьера с корректными данными")
    def test_create_courier_with_valid_data(self):
        payload = generate_courier_data()
        response = requests.post(COURIER_URL, json=payload, timeout=10)

        try:
            assert response.status_code == 201
            assert response.json() == {"ok": True}
        finally:
            if response.status_code == 201:
                delete_created_courier(payload)


    @allure.title("Создание курьера с занятым логином ({param_id})")
    @pytest.mark.parametrize(
        "changed_fields",
        [
            pytest.param({}, id="same_data"),
            pytest.param({"password": "differentpass67", "firstName": "Другой курьер"}, id="same_login"),
        ],
    )
    def test_cannot_create_courier_with_existing_login(self, changed_fields):
        payload = generate_courier_data()
        create_response = requests.post(COURIER_URL, json=payload, timeout=10)
        assert create_response.status_code == 201

        try:
            duplicate_payload = payload.copy()
            duplicate_payload.update(changed_fields)

            response = requests.post(COURIER_URL, json=duplicate_payload, timeout=10)

            assert response.status_code == 409
            assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
        finally:
            delete_created_courier(payload)


    @allure.title("Создание курьера без обязательного поля ({param_id})")
    @pytest.mark.parametrize(
        "missing_field",
        [
            pytest.param("login", id="without_login"),
            pytest.param("password", id="without_password"),
        ],
    )
    def test_cannot_create_courier_without_required_field(self, missing_field):
        payload = generate_courier_data()
        del payload[missing_field]

        response = requests.post(COURIER_URL, json=payload, timeout=10)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"


        