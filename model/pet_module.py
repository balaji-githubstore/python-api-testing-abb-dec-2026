from dataclasses import dataclass
from typing import List
from typing import List, Optional

# class Category:
#     def __init__(self, id, name):
#         self._id = id
#         self._name = name

#     @property
#     def id(self):
#         return self._id

#     @id.setter
#     def id(self, value):
#         self._id = value

#     @property
#     def name(self):
#         return self._name

#     @name.setter
#     def name(self, value):
#         self._name = value

@dataclass
class Category:
    id: int
    name: str


@dataclass
class Tag:
    id: int
    name: str


@dataclass
class Pet:
    id: int
    name: str
    status: str
    category: Optional[Category] = None
    photoUrls: List[str] = None
    tags: List[Tag] = None


@dataclass
class DeletePet:
    code: int
    type: str
    message: str
