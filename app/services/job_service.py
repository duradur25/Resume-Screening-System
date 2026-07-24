from app.models.rss_models import Job
from app.schemas.job_schema import JobCreate

async def create_job(data: JobCreate):
    job= Job(
        role= data.role,
        skills_required= data.skills_required
    )

    await job.insert()

    return {"message": "job inserted"}

async def get_job():
    jobs= await Job.find_all().to_list()

    data= []

    for job in jobs:
        data.append({
            "id": str(job.id),
            "role": job.role,
            "skills_required": job.skills_required
        })

    return {"job": data}