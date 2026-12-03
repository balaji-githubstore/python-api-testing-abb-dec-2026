# import pytest
import json
import requests
from urllib.parse import urljoin
# pet_file = r"D:\Mine\Company\ABB Dec 2026\AutomationProject\data\pet_data.json"

# json_obj = json.load(fp=open(pet_file, "r"))

# add_pet_data = json_obj["addPet"]

# print(add_pet_data)

BASE_URL = "https://petstore.swagger.io/v2"
resource = "v2/pet"

json_path = r"D:\Mine\Company\ABB Dec 2026\AutomationFramework\data\pet_data.json"
json_obj = json.load(fp=open(json_path, "r"))
payload = json_obj["addPet"]

headers = {"Content-Type": "application/json", "api_key": "special-key"}

response = requests.request("POST", urljoin(
    BASE_URL, resource), headers=headers, json=payload)

print(response.status_code)
print(response.json())


print(urljoin(
    BASE_URL, resource))