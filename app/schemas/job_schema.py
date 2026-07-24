from pydantic import BaseModel

class JobCreate(BaseModel):
    role: str
    skills_required: list[str]

class JobOut(BaseModel):
    id: str
    role: str
    skills_required: list[str]