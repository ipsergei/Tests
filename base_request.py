import requests


class BaseRequest:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint):
        return requests.get(self.base_url + endpoint, timeout=10)

    def post(self, endpoint, data):
        return requests.post(self.base_url + endpoint, json=data, timeout=10)

    def put(self, endpoint, data):
        return requests.put(self.base_url + endpoint, json=data, timeout=10)

    def delete(self, endpoint):
        return requests.delete(self.base_url + endpoint, timeout=10)