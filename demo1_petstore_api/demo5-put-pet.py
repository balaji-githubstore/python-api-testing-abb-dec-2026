from model.pet_module import Pet
import requests
from dacite import from_dict

BASE_URL = "https://petstore.swagger.io/v2"

add_pet_resource = "/pet"

headers = {"Content-Type": "application/json", "api_key": "special-key"}

req_body = """
{
    "id": 8521,
    "category": {
        "id": 444,
        "name": "string"
    },
    "name": "doggie-8521",
    "photoUrls": [
        "string"
    ],
    "tags": [
        {
            "id": 0,
            "name": "string"
        }
    ],
    "status": "available"
}
"""

response = requests.put(BASE_URL+add_pet_resource, headers=headers, data=req_body)
data=response.json()
print(response.status_code)

# print(data)
# print(data["id"])
# convert dictionary (data) --> Pet object (Pet model)
pet=from_dict(data_class=Pet,data=data)

print(pet.id)
print(pet.name)
print(pet.category.id)
