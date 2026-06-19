
import pytest
import requests
import allure
from faker import Faker
from urls import Urls
from data import MESSAGE_UNAUTHORISED
from helpers import create_update_payload

fake = Faker()

class TestUpdateUser:

    @allure.title("Проверка обновления данных пользователя с авторизацией")
    @pytest.mark.parametrize("field, new_value", [
        ("name", fake.name()),
        ("email", f"new_{fake.random_int(1000, 9999)}@yandex.ru"),
    ])
    def test_update_user_with_authorization(self, create_user, field, new_value):

        user_data, response_data, status_code, access_token = create_user
        update_payload = create_update_payload(field, new_value)

        headers = {"Authorization": access_token}
        response = requests.patch(Urls.UPDATE_USER, json=update_payload, headers=headers)
        response_json = response.json()

        assert response.status_code == 200
        assert response_json['success'] is True
        assert response_json['user'][field] == new_value

    @allure.title("Проверка обновления пароля пользователя с авторизацией")
    def test_update_password_with_authorization(self, create_user):

        user_data, response_data, status_code, access_token = create_user
        update_payload = create_update_payload("password", "new_password_123")

        headers = {"Authorization": access_token}
        response = requests.patch(Urls.UPDATE_USER, json=update_payload, headers=headers)
        response_json = response.json()

        assert response.status_code == 200
        assert response_json['success'] is True

    @allure.title("Проверка обновления данных пользователя без авторизации")
    @pytest.mark.parametrize("field, new_value", [
        ("name", fake.name()),
        ("email", f"new_{fake.random_int(1000, 9999)}@yandex.ru"),
        ("password", "new_password"),
    ])
    def test_update_user_without_authorization(self, create_user, field, new_value):

        user_data, response_data, status_code, access_token = create_user
        update_payload = create_update_payload(field, new_value)

        response = requests.patch(Urls.UPDATE_USER, json=update_payload)
        response_json = response.json()

        assert response.status_code == 401
        assert response_json['success'] is False
        assert response_json['message'] == MESSAGE_UNAUTHORISED
