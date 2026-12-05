import requests
import pytest

from config import BASE_URL


@pytest.fixture
def pet_id():
    response = requests.post(BASE_URL, json={"name": "cat"})

    assert response.status_code == 200

    return response.json()["id"]
