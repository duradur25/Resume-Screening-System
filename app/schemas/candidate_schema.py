from pydantic import BaseModel, EmailStr

class CandidateRegister(BaseModel):
    name: str
    email: EmailStr
    role: str
    skills: list[str]

class CandidateOut(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str
    skills: list[str]
