import json
import os

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))


def read_json(file_name):
    file_path = os.path.join(ROOT_DIR, "data", file_name)
    json_obj = json.load(fp=open(file_path, "r"))
    return json_obj

def read_json_value(file_name,key):
    file_path = os.path.join(ROOT_DIR, "data", file_name)
    json_obj = json.load(fp=open(file_path, "r"))
    return json_obj[key]


# print(read_json("pet_data.json")["addPet"])
