from pydantic import BaseModel, EmailStr
from typing import List

class Book(BaseModel):
    title: str
    author: str
    year: int
    available: bool

class User(BaseModel):
    name: str
    email: EmailStr
    membership_id: str
    