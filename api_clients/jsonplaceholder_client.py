import os
import requests

class JsonPlaceholderClient:
    def __init__(self, base_url=None, timeout=10):
        self.base_url = base_url or os.getenv('BASE_URL', 'https://jsonplaceholder.typicode.com')
        self.session = requests.Session()
        self.session.headers.update({'Accept': 'application/json'})
        self.timeout = timeout

    def _url(self, path):
        return f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"

    def get(self, path, params=None):
        return self.session.get(self._url(path), params=params, timeout=self.timeout)

    def post(self, path, json=None):
        return self.session.post(self._url(path), json=json, timeout=self.timeout)

    def put(self, path, json=None):
        return self.session.put(self._url(path), json=json, timeout=self.timeout)

    def delete(self, path):
        return self.session.delete(self._url(path), timeout=self.timeout)