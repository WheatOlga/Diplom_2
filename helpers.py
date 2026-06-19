
from faker import Faker

fake = Faker()

# Генерирует уникальные данные пользователя
def generate_user_data():

    return {
        "name": fake.name(),
        "email": f"test_{fake.random_int(1000, 9999)}@yandex.ru",
        "password": fake.password()
    }

# Создает payload для логина
def create_login_payload(email, password):

    return {"email": email, "password": password}

# Создает payload для обновления поля пользователя
def create_update_payload(field, value):

    return {field: value}


# Создает payload для заказа
def create_order_payload(ingredients):

    return {"ingredients": ingredients}
