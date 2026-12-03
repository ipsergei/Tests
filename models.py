from pydantic import BaseModel


class User(BaseModel):
    id: int
    username: str
    firstName: str
    lastName: str
    email: str
    password: str
    phone: str
    userStatus: int


class Order(BaseModel):
    id: int
    petId: int
    quantity: int
    shipDate: str
    status: str
    complete: bool


if __name__ == "__main__":
    user = User(
        id=1,
        username="student_kt5",
        firstName="Test",
        lastName="Student",
        email="student@example.com",
        password="test123",
        phone="123456",
        userStatus=0
    )
    print(user.model_dump_json(indent=4))