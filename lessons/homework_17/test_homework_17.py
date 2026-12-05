import requests

from config import BASE_URL


def test_post_pet():
    response = requests.post(BASE_URL, json={"name": "cat"})

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["name"] == "cat"
    assert "id" in response.json()


def test_get_pet(pet_id):
    response = requests.get(f"{BASE_URL}/{pet_id}")

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == pet_id


def test_put_pet(pet_id):
    response = requests.put(BASE_URL, json={"id": pet_id, "name": "cat_doggie"})

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["name"] == "cat_doggie"
    assert response.json()["id"] == pet_id


def test_delete_pet(pet_id):
    response = requests.delete(f"{BASE_URL}/{pet_id}")

    print(response.status_code)

    assert response.status_code == 200

    # проверка, что питомец удален
    response_get = requests.get(f"{BASE_URL}/{pet_id}")

    print(response_get.status_code)

    assert response_get.status_code == 404
