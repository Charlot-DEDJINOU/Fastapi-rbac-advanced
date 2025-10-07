from pydantic import BaseModel
from typing import List

class RoleCreate(BaseModel):
    name: str
    description: str | None = None
    permissions: List[str] = []  # permission codes

class RoleOut(BaseModel):
    id: str
    name: str
    description: str | None
    permissions: List[str]
    class Config:
        from_attributes = True