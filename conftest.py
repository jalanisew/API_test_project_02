import os
import pytest
from dotenv import load_dotenv
from api_clients.jsonplaceholder_client import JsonPlaceholderClient

load_dotenv()

@pytest.fixture(scope='session')
def base_url():
    return os.getenv('BASE_URL', 'https://jsonplaceholder.typicode.com')

@pytest.fixture(scope='session')
def client(base_url):
    return JsonPlaceholderClient(base_url=base_url)