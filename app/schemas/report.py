from pydantic import BaseModel

class ReportCreate(BaseModel):
    title: str
    body: str

class ReportUpdate(BaseModel):
    title: str | None = None
    body: str | None = None

class ReportOut(BaseModel):
    id: str
    title: str
    body: str
    owner_id: str | None
    class Config:
        from_attributes = True