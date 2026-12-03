from base_request import BaseRequest
from models import User


class UserRequests(BaseRequest):
    def create_user(self, data):
        return self.post("/user", data)

    def get_user(self, username):
        return self.get(f"/user/{username}")

    def update_user(self, username, data):
        return self.put(f"/user/{username}", data)

    def delete_user(self, username):
        return self.delete(f"/user/{username}")


if __name__ == "__main__":
    api = UserRequests("https://petstore.swagger.io/v2")

    user = User(
        id=0,
        username="student_kt5_demo",
        firstName="Test",
        lastName="Student",
        email="student@example.com",
        password="test123",
        phone="123456",
        userStatus=0
    )

    response = api.create_user(user.model_dump())
    print("POST:", response.status_code)

    response = api.get_user(user.username)
    received_user = User.model_validate(response.json())
    print("GET:", response.status_code, received_user.username)

    user.firstName = "Updated"
    response = api.update_user(user.username, user.model_dump())
    print("PUT:", response.status_code)

    response = api.delete_user(user.username)
    print("DELETE:", response.status_code)