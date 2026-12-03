from base_request import BaseRequest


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

    user = {
        "id": 0,
        "username": "student_kt4_demo",
        "firstName": "Test",
        "lastName": "Student",
        "email": "student@example.com",
        "password": "test123",
        "phone": "123456",
        "userStatus": 0
    }

    response = api.create_user(user)
    print("POST:", response.status_code, response.text)

    response = api.get_user(user["username"])
    print("GET:", response.status_code, response.text)

    user["firstName"] = "Updated"
    response = api.update_user(user["username"], user)
    print("PUT:", response.status_code, response.text)

    response = api.delete_user(user["username"])
    print("DELETE:", response.status_code, response.text)