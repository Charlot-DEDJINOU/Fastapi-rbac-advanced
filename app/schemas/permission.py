from pydantic import BaseModel

class PermissionCreate(BaseModel):
    code: str
    description: str | None = None

class PermissionOut(BaseModel):
    id: str
    code: str
    description: str | None
    class Config:
        from_attributes = True