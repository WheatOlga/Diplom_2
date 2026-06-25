import pytest
import requests
from helpers import generate_user_data
from urls import Urls


@pytest.fixture
def create_user():

    user_data = generate_user_data()

    response = requests.post(Urls.CREATE_USER, json=user_data)
    response_data = response.json()
    access_token = response_data.get('accessToken')

    yield user_data, response_data, response.status_code, access_token

    if access_token:
        requests.delete(Urls.DELETE_USER, headers={'Authorization': access_token})


@pytest.fixture
def get_ingredients():

    response = requests.get(Urls.GET_INGREDIENTS)
    response_json = response.json()
    return [item['_id'] for item in response_json['data']]

