import requests

from constants import ORDERS_URL


class TestOrderList:
    def test_returns_list_of_orders(self):
        response = requests.get(ORDERS_URL, timeout=10)

        assert response.status_code == 200

        body = response.json()
        orders = body["orders"]
        assert type(orders) == list