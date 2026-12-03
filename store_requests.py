from base_request import BaseRequest


class StoreRequests(BaseRequest):
    def create_order(self, data):
        return self.post("/store/order", data)

    def get_order(self, order_id):
        return self.get(f"/store/order/{order_id}")

    def delete_order(self, order_id):
        return self.delete(f"/store/order/{order_id}")

    def get_inventory(self):
        return self.get("/store/inventory")


if __name__ == "__main__":
    api = StoreRequests("https://petstore.swagger.io/v2")

    order = {
        "id": 8,
        "petId": 10,
        "quantity": 1,
        "shipDate": "2026-12-04T12:00:00Z",
        "status": "placed",
        "complete": False
    }

    response = api.create_order(order)
    print("POST:", response.status_code, response.text)

    response = api.get_order(order["id"])
    print("GET:", response.status_code, response.text)

    response = api.get_inventory()
    print("GET inventory:", response.status_code, response.text)

    response = api.delete_order(order["id"])
    print("DELETE:", response.status_code, response.text)