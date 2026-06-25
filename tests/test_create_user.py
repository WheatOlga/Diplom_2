import pytest
import requests
import allure
from faker import Faker
from urls import Urls
from data import MESSAGE_USER_EXISTS, MESSAGE_REQUIRED_FIELDS

fake = Faker()

class TestCreateUser:

    @allure.title("Проверка создания уникального пользователя")
    def test_create_unique_user(self):

        user_data = {
                "name": fake.name(),
                "email": fake.email(),
                "password": fake.password(length=10)
            }
        response = requests.post(Urls.CREATE_USER, json=user_data)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] is True
        assert response_data['user']['name'] == user_data['name']
        assert response_data['user']['email'] == user_data['email']

    @allure.title("Проверка создания существующего пользователя")
    def test_create_existing_user(self, create_user):

        user_data, _, _, _ = create_user
        response_2 = requests.post(Urls.CREATE_USER, json=user_data)
        response_data_2 = response_2.json()

        assert response_2.status_code == 403
        assert response_data_2['message'] == MESSAGE_USER_EXISTS

    @allure.title("Проверка создания пользователя без заполнения обязательного поля")
    @pytest.mark.parametrize("incomplete_data", [
        {"name": "", "email": "test@test33.ru", "password": "Qwerty123!"},
        {"name": "Test", "email": "", "password": "Qwerty123!"},
        {"name": "Test", "email": "test@test33.ru", "password": ""},
    ])
    def test_create_user_without_required_field(self, incomplete_data):

        response = requests.post(Urls.CREATE_USER, json=incomplete_data)
        response_data = response.json()

        assert response.status_code == 403
        assert response_data['success'] is False
        assert response_data['message'] == MESSAGE_REQUIRED_FIELDS
