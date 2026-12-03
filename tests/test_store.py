import allure

from models import Order
from store_requests import StoreRequests


@allure.feature("Store")
@allure.title("Создание и получение заказа")
def test_create_order():
    api = StoreRequests("https://petstore.swagger.io/v2")

    order_id = 8

    order = Order(
        id=order_id,
        petId=10,
        quantity=1,
        shipDate="2026-12-04T12:00:00Z",
        status="placed",
        complete=False
    )

    try:
        with allure.step("Создать заказ"):
            response = api.create_order(order.model_dump())
            assert response.status_code == 200

        with allure.step("Получить заказ"):
            response = api.get_order(order.id)
            assert response.status_code == 200

            received_order = Order.model_validate(response.json())
            assert received_order.id == order.id
            assert received_order.quantity == order.quantity
    finally:
        with allure.step("Удалить тестовый заказ"):
            api.delete_order(order.id)