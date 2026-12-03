import uuid
import allure

from models import User
from user_requests import UserRequests


@allure.feature("User")
@allure.title("Создание и получение пользователя")
def test_create_user():
    api = UserRequests("https://petstore.swagger.io/v2")

    username = "student_" + uuid.uuid4().hex[:12]

    user = User(
        id=0,
        username=username,
        firstName="Test",
        lastName="Student",
        email="student@example.com",
        password="test123",
        phone="123456",
        userStatus=0
    )

    try:
        with allure.step("Создать пользователя"):
            response = api.create_user(user.model_dump())
            assert response.status_code == 200

        with allure.step("Получить пользователя"):
            response = api.get_user(username)
            assert response.status_code == 200

            received_user = User.model_validate(response.json())
            assert received_user.username == username
            assert received_user.firstName == "Test"
    finally:
        with allure.step("Удалить тестового пользователя"):
            api.delete_user(username)