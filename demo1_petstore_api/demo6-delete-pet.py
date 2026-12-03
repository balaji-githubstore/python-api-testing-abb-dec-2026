import requests
from dacite import from_dict
from model.pet_module import DeletePet

headers={"api_key":"special-key"}

response=requests.delete("https://petstore.swagger.io/v2/pet/8521",headers=headers)

print(response.status_code)
print(response.json())

print(response.json()["message"])

deletePet=from_dict(data_class=DeletePet,data=response.json())

print(deletePet.code)
print(deletePet.type)
print(deletePet.message)