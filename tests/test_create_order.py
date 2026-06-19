
import pytest
import requests
import allure
from urls import Urls
from data import MESSAGE_INGREDIENT_IDS_REQUIRED, INVALID_INGREDIENT_HASH, EMPTY_INGREDIENTS
from helpers import create_order_payload


class TestCreateOrder:

    @allure.title("Проверка успешного создания заказа с авторизацией и с ингридиентами")
    def test_create_order_with_authorization(self, create_user, get_ingredients):

        user_data, response_data, status_code, access_token = create_user
        ingredients = get_ingredients[:2]
        order_payload = create_order_payload(ingredients)
        
        headers = {"Authorization": access_token}
        response = requests.post(Urls.CREATE_ORDER, json=order_payload, headers=headers)
        response_json = response.json()
        
        assert response.status_code == 200
        assert response_json['success'] is True
        assert 'name' in response_json
        assert 'order' in response_json
        assert 'number' in response_json['order']


    @allure.title("Проверка создания заказа без авторизацией")
    def test_create_order_without_authorization(self, get_ingredients):

        ingredients = get_ingredients[:2]
        order_payload = create_order_payload(ingredients)

        response = requests.post(Urls.CREATE_ORDER, json=order_payload)
        response_json = response.json()
        
        assert response.status_code == 200
        assert response_json['success'] is True
        assert 'order' in response_json
        assert 'number' in response_json['order']

    @allure.title("Проверка создания заказа авторизованного пользователя без ингрииентов")
    def test_create_order_without_ingredients(self, create_user):

        user_data, response_data, status_code, access_token = create_user
        order_payload = create_order_payload(EMPTY_INGREDIENTS)
        
        headers = {"Authorization": access_token}
        response = requests.post(Urls.CREATE_ORDER, json=order_payload, headers=headers)
        response_json = response.json()
        
        assert response.status_code == 400
        assert response_json['success'] is False
        assert response_json['message'] == MESSAGE_INGREDIENT_IDS_REQUIRED

    @allure.title("Проверка создания заказа авторизованного пользователя с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, create_user):

        user_data, response_data, status_code, access_token = create_user
        order_payload = create_order_payload([INVALID_INGREDIENT_HASH])
        
        headers = {"Authorization": access_token}
        response = requests.post(Urls.CREATE_ORDER, json=order_payload, headers=headers)

        assert response.status_code == 500
        