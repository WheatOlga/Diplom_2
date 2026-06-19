
import pytest
import requests
from urls import Urls
from data import MESSAGE_UNAUTHORISED
from helpers import create_order_payload
import allure


class TestGetOrders:

    @allure.title("Проверка получения заказов авторизованного пользователя")
    def test_get_orders_with_authorization(self, create_user, get_ingredients):
  
        user_data, response_data, status_code, access_token = create_user
        
        ingredients = get_ingredients[:2]
        order_payload = create_order_payload(ingredients)
        headers = {"Authorization": access_token}
        requests.post(Urls.GET_ORDER_FOR_USER, json=order_payload, headers=headers)
        response = requests.get(Urls.GET_ORDER_FOR_USER, headers=headers)
        response_json = response.json()

        assert response.status_code == 200
        assert response_json['success'] is True
        assert 'orders' in response_json
        assert len(response_json['orders']) > 0
        

    @allure.title("Проверка получения заказов неавторизованного пользователя")
    def test_get_orders_without_authorization(self):
 
        response = requests.get(Urls.GET_ORDER_FOR_USER)
        response_json = response.json()
        
        assert response.status_code == 401
        assert response_json['success'] is False
        assert response_json['message'] == MESSAGE_UNAUTHORISED