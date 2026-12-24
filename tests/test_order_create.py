import allure
import pytest
import requests

from constants import ORDERS_URL
from helpers import cancel_order, order_data


class TestOrderCreate:
    @allure.title("Создание заказа с вариантом цвета ({param_id})")
    @pytest.mark.parametrize(
        "color",
        [
            pytest.param(["BLACK"], id="black"),
            pytest.param(["GREY"], id="grey"),
            pytest.param(["BLACK", "GREY"], id="both_colors"),
            pytest.param(None, id="without_color"),
        ],
    )
    def test_create_order_with_color_option(self, color):
        payload = order_data()

        if color is not None:
            payload["color"] = color

        response = requests.post(ORDERS_URL, json=payload, timeout=10)
        assert response.status_code == 201

        body = response.json()
        assert "track" in body
        track = body["track"]
        assert type(track) == int

        cancel_order(track)

