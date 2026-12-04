from utilities.json_reader import read_json_value
from utilities.assertion import assert_status_code, assert_json_value, assert_equal
from dacite import from_dict
from models.pet_model import Pet


def test_add_valid_pet(pet_service):

    # pet_service --> fixture from conftest.py --> creates object for PetService() and return

    # load addPet from json as payload
    payload = read_json_value("pet_data.json", "addPet")

    # call the PetService add_pet() to add the pet to the store
    response = pet_service.add_pet(payload=payload)

    # covert response.json() --> Pet Model
    # coversion to model binding will validate schema as per the model creation
    pet_model = from_dict(data_class=Pet, data=response.json())

    # asserting status code as 200
    assert_status_code(response=response, expected_status=200)

    # assertion - pet_model.id == payload id
    assert_equal(pet_model.id, payload["id"])


def test_update_valid_pet(pet_service):
    payload = read_json_value("pet_data.json", "updatePet")

    response = pet_service.update_pet(payload=payload)
    assert_status_code(response=response, expected_status=200)
    assert_json_value(response=response, key="status",
                      expected_value=payload["status"])


def test_get_valid_pet(pet_service, pet_id):
    response = pet_service.get_pet(pet_id=pet_id)
    assert_status_code(response=response, expected_status=200)
    assert_json_value(response=response, key="id", expected_value=pet_id)


def test_delete_pet(pet_service, pet_id):
    response = pet_service.delete_pet(pet_id=pet_id)
    assert_status_code(response=response, expected_status=200)
    response = pet_service.delete_pet(pet_id=pet_id)
    assert_status_code(response=response, expected_status=404)
