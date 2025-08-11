from pydantic import BaseModel
from typing import List, Optional

class Address(BaseModel):
    id: int
    street: str
    city: str
    state: str
    zip_code: str
    country: str
    address_type: str  # e.g., 'home', 'work', 'billing', etc.

class User(BaseModel):
    id: int
    name: str
    email: str
    addresses: Optional[List[Address]] = None