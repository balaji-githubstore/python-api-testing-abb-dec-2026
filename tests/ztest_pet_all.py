import pytest
import json
import requests
from urllib.parse import urljoin
from assertpy import assert_that

BASE_URL = "https://petstore.swagger.io"


def test_add_valid_pet():
    resource = "/v2/pet"

    json_path = r"D:\Mine\Company\ABB Dec 2026\AutomationFramework\data\pet_data.json"
    json_obj = json.load(fp=open(json_path, "r"))
    payload = json_obj["addPet"]
    headers = {"Content-Type": "application/json", "api_key": "special-key"}
    response=requests.request("POST", urljoin(BASE_URL,resource), headers=headers, json=payload)
    assert_that(response.status_code).is_equal_to(200)


def test_update_valid_pet():
    resource = "/v2/pet"

    json_path = r"D:\Mine\Company\ABB Dec 2026\AutomationFramework\data\pet_data.json"
    json_obj = json.load(fp=open(json_path, "r"))
    payload = json_obj["updatePet"]
    headers = {"Content-Type": "application/json", "api_key": "special-key"}
    response=requests.request("PUT", urljoin(BASE_URL,resource), headers=headers, json=payload)
    assert_that(response.status_code).is_equal_to(200)
    assert_that(response.json()["status"]).is_equal_to("pending")
    

def test_get_valid_pet():
    json_path = r"D:\Mine\Company\ABB Dec 2026\AutomationFramework\data\pet_data.json"
    json_obj = json.load(fp=open(json_path, "r"))
    pet_id = json_obj["addPet"]["id"]

    resource = "/v2/pet/"+str(pet_id)
    response=requests.request("GET", urljoin(BASE_URL,resource))
    assert_that(response.status_code).is_equal_to(200)
    assert_that(response.json()["id"]).is_equal_to(pet_id)

def test_delete_valid_pet():
    json_path = r"D:\Mine\Company\ABB Dec 2026\AutomationFramework\data\pet_data.json"
    json_obj = json.load(fp=open(json_path, "r"))
    pet_id = json_obj["addPet"]["id"]

    resource = "/v2/pet/"+str(pet_id)
    headers = {"api_key": "special-key"}
    response=requests.request("DELETE", urljoin(BASE_URL,resource),headers=headers)
    assert_that(response.status_code).is_equal_to(200)