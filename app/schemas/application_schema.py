from pydantic import BaseModel
from app.models.rss_models import ApplicationStatus

class ApplicationSubmit(BaseModel):
    candidate_id: str
    job_id: str

class ApplicationOut(BaseModel):
    id: str
    candidate_id: str
    job_id: str
    status: ApplicationStatus
    resume_score: float