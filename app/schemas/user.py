from pydantic import BaseModel, Field
from typing import List

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6)
    roles: List[str] = []  # role names

class UserOut(BaseModel):
    id: str
    username: str
    is_active: bool
    roles: List[str]
    class Config:
        from_attributes = True