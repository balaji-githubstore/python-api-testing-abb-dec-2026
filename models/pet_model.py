
from dataclasses import dataclass
from typing import List
from typing import List, Optional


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
