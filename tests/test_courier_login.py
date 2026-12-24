import allure
import requests
import pytest

from constants import COURIER_LOGIN_URL


class TestCourierLogin:

    @allure.title("Вход курьера с корректным логином и паролем")
    def test_courier_can_log_in(self, courier_credentials):
        response = requests.post(COURIER_LOGIN_URL, json=courier_credentials, timeout=10)

        assert response.status_code == 200

        body = response.json()
        assert "id" in body
        assert type(body["id"]) == int


    @allure.title("Вход курьера с неверным паролем")
    def test_courier_cannot_log_in_with_wrong_password(self, courier_credentials):
        payload = courier_credentials.copy()
        payload["password"] = courier_credentials["password"] + "_new_pass"

        response = requests.post(COURIER_LOGIN_URL, json=payload, timeout=10)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"


    @allure.title("Вход под несуществующим логином")
    def test_nonexistent_courier_cannot_log_in(self, courier_credentials):
        payload = courier_credentials.copy()
        payload["login"] = courier_credentials["login"] + "_new_login"

        response = requests.post(COURIER_LOGIN_URL, json=payload, timeout=10)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"


    @allure.title("Вход курьера без обязательного поля ({param_id})")
    @pytest.mark.parametrize(
        "missing_field",
        [
            pytest.param("login", id="without_login"),
            pytest.param("password", id="without_password"),
        ],
    )
    def test_courier_cannot_log_in_without_required_field(self, courier_credentials, missing_field):
        payload = courier_credentials.copy()
        del payload[missing_field]

        response = requests.post(COURIER_LOGIN_URL, json=payload, timeout=10)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

        