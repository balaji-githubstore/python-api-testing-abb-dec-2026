from model.pet_module import Pet
import requests
from dacite import from_dict

response = requests.get("https://petstore.swagger.io/v2/pet/findByStatus?status=sold")

# json response to python dictionary
data = response.json()
print(data[0])

# pets=[]

# for pet in data:
#     pet_model = from_dict(data_class=Pet, data=pet)
#     pets.append(pet_model)

# print(pets[0])

# list of dictionary --> list(Pet)
pets = [from_dict(data_class=Pet, data=pet) for pet in data]

# print(pets[0])

# for pet in pets:
#     print(pet.status)
#     print(pet.id)
#     print(pet.category.id)

# colors=["red","green","yellow"]

# new_colors=[]
# for color in colors:
#     new_colors.append(str(color).upper())

# print(new_colors)

# new_colors1 = [str(color).upper() for color in colors]
# print(new_colors1)

all_pet_id=[pet.id for pet in pets]
print(all_pet_id)
