from beanie import Document, Link
from pydantic import EmailStr
from enum import Enum
import pymongo

class Candidate(Document):
    name: str
    email: EmailStr
    role: str
    skills: list[str]

    class Settings:
        name= "candidates"
        indexes= [
            [
                ("name", pymongo.TEXT),
                ("email", pymongo.ASCENDING)
            ]
        ]


class Job(Document):
    role: str
    skills_required: list[str]

    class Settings:
        name= "jobs"
        indexes= [
            [
                ("role", pymongo.TEXT)
            ]
        ]


class ApplicationStatus(str, Enum):
    accepted= "accepted"
    rejected= "rejected"
    pending= "pending"

class Application(Document):
    candidate: Link[Candidate]
    job: Link[Job]
    status: ApplicationStatus = ApplicationStatus.pending
    resume_score: float | None= None

    class Settings:
        name= "applications"
        indexes= [
            [
                ("resume_score", pymongo.ASCENDING),
            ]
        ]

