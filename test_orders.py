# Вадим Анциферов, 33-я когорта — Финальный проект. Инженер по тестированию плюс
import requests_data
import allure
import send_requests



@allure.title("Ручка /api/v1/orders/track?t= - успешное получение заказа по треку")
@allure.description("Проверяем стаутус код")
def test_success_create_orders():
    with allure.step("Создаем заказ"):
        response_create_orders = send_requests.create_orders(requests_data.CREATE_ORDERS_BODY)
    with allure.step("Проверка статуса кода успешного создания заказа"):
        assert response_create_orders.status_code == 201
    with allure.step("Сохранение номера трека в переменную track_id"):
        track_id = response_create_orders.json()["track"]
    with allure.step("Проверка содержания в ответе в json слова track"):
        json_create_orders = response_create_orders.json()
        assert "track" in json_create_orders
    with allure.step("Сохранение в переменной track_id номера трека"):
        track_id = json_create_orders["track"]
    with allure.step("Проверка статус кода размещенного заказа"):
        receiving_track_orders_response = send_requests.receiving_track_orders(track_id)
        assert receiving_track_orders_response.status_code == 200

