from model.pet_module import Pet
import requests
from dacite import from_dict

response = requests.get("https://petstore.swagger.io/v2/pet/988")

# json response to python dictionary
data = response.json()

# print(data)
# print(data["id"])
# print(data["name"])

# dictionary --> Dataclass object

# if you need only id, name, status then use get()
# pet=Pet(id=data.get("id"),name=data.get("name"),status=data.get("status"))

# extract all key value pair and bind to Pet object.
# if any new key that is not available in Pet class - will throw error
# pet = Pet(**data)

# Automatically convert nested dictionaries and lists
pet = from_dict(data_class=Pet, data=data)

print(pet.id)
print(pet.name)
print(pet.status)

print(pet.category.id)
print(pet.category.name)

print(pet.photoUrls)
print(pet.photoUrls[0])

print(pet.tags)
print(pet.tags[0].id)

# add pet, put pet, delete the pet with api key 

