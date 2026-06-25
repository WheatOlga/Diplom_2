
import pytest
import requests
import allure
from urls import Urls
from data import MESSAGE_INCORRECT_EMAIL_PASSWORD, WRONG_PASSWORD, WRONG_EMAIL
from helpers import create_login_payload


class TestLoginUser:

    @allure.title("Проверка авторизации под существующим пользователем")
    def test_login_existing_user(self, create_user):

        user_data, response_data, status_code, access_token = create_user
        login_payload = create_login_payload(user_data["email"], user_data["password"])

        response = requests.post(Urls.LOGIN_USER, json=login_payload)
        response_json = response.json()

        assert response.status_code == 200
        assert response_json['success'] is True
        assert "accessToken" in response_json
        assert "refreshToken" in response_json

    @allure.title("Проверка авторизации пользователя с некорректным паролем")
    def test_login_incorrect_password(self, create_user):

        user_data, response_data, status_code, access_token = create_user
        login_payload = create_login_payload(user_data["email"], WRONG_PASSWORD)

        response = requests.post(Urls.LOGIN_USER, json=login_payload)
        response_json = response.json()

        assert response.status_code == 401
        assert response_json['success'] is False
        assert response_json['message'] == MESSAGE_INCORRECT_EMAIL_PASSWORD
        
    @allure.title("Проверка авторизации пользователя с некорректным email")
    def test_login_incorrect_email(self, create_user):

        user_data, response_data, status_code, access_token = create_user
        login_payload = create_login_payload(WRONG_EMAIL, user_data["password"])

        response = requests.post(Urls.LOGIN_USER, json=login_payload)
        response_json = response.json()

        assert response.status_code == 401
        assert response_json['success'] is False
        assert response_json['message'] == MESSAGE_INCORRECT_EMAIL_PASSWORD
