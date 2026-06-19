class Urls:
    BASE_URL = "https://qa-stellarburgers.education-services.ru"

    LOGIN_USER = BASE_URL + "/api/auth/login" # логин пользователя
    CREATE_USER = BASE_URL + "/api/auth/register" # создание пользователя
    UPDATE_USER = BASE_URL + "/api/auth/user" # изменения данных пользователя
    CREATE_ORDER = BASE_URL + "/api/orders" # создание заказа
    GET_ORDER_FOR_USER = BASE_URL + "/api/orders"  # получение заказов конкретного пользователя
    DELETE_USER = BASE_URL + "/api/auth/user" # удаление пользователя
    GET_INGREDIENTS = BASE_URL + "/api/ingredients" # получение данных об ингредиентах