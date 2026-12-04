import pytest

from services.pet_service import PetService
from utilities.json_reader import read_json


@pytest.fixture(scope="function")
def pet_service():
    return PetService()

# used only for get pet by id. we are adding and sending the pet to be searched
@pytest.fixture(scope="function")
def pet_id(pet_service):
    data = read_json("pet_data.json")
    payload = data["addPet"]

    response = pet_service.add_pet(payload=payload)
    created_pet_id = payload["id"]
    yield created_pet_id
    # clean after test execution
    pet_service.delete_pet(created_pet_id)
