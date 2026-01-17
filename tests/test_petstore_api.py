import time
import uuid
import pytest
import requests


def _unique_pet_payload():
    pet_id = int(time.time() * 1000)
    name = f"alize-pet-{uuid.uuid4().hex[:8]}"

    return {
        "id": pet_id,
        "category": {"id": 1, "name": "dogs"},
        "name": name,
        "photoUrls": ["https://example.com/pet.png"],
        "tags": [{"id": 1, "name": "qa"}],
        "status": "available",
    }


@pytest.mark.api
def test_petstore_crud_happy_path(petstore_base_url):
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})

    # CREATE
    payload = _unique_pet_payload()
    create_res = session.post(f"{petstore_base_url}/pet", json=payload)
    assert create_res.status_code == 200

    created = create_res.json()
    pet_id = created["id"]

    # READ
    get_res = session.get(f"{petstore_base_url}/pet/{pet_id}")
    assert get_res.status_code == 200

    # UPDATE
    updated_payload = {**created, "name": payload["name"] + "-updated", "status": "sold"}
    put_res = session.put(f"{petstore_base_url}/pet", json=updated_payload)
    assert put_res.status_code == 200

    # DELETE
    del_res = session.delete(f"{petstore_base_url}/pet/{pet_id}")
    assert del_res.status_code in (200, 204)

    # VERIFY DELETE
    get_after = session.get(f"{petstore_base_url}/pet/{pet_id}")
    assert get_after.status_code == 404


@pytest.mark.api
def test_get_non_existing_pet_returns_404(petstore_base_url):
    res = requests.get(f"{petstore_base_url}/pet/999999999999")
    assert res.status_code == 404


@pytest.mark.api
def test_get_pet_with_non_integer_id_returns_4xx(petstore_base_url):
    """
    Negative: petId path parameter is expected to be an integer.
    Using a non-integer should return a client error (400/404 depending on implementation).
    This is more deterministic than relying on request-body validation.
    """
    res = requests.get(f"{petstore_base_url}/pet/not-a-number")
    assert 400 <= res.status_code < 500, f"Expected 4xx, got {res.status_code}: {res.text}"
