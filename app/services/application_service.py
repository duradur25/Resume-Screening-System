from app.models.rss_models import Application, Candidate, Job, ApplicationStatus
from fastapi import HTTPException
from app.utils.match import extract_matched_skills

async def submit_application(candidate_id: str, job_id: str):
    candidate= await Candidate.get(candidate_id)
    job= await Job.get(job_id)
    
    if not candidate or not job:
        raise HTTPException(
            status_code= 404,
            detail= "candidate or job not found"
        )


    matched_skills = extract_matched_skills(candidate.skills, job.skills_required)
    matched_score= 0

    matched_score += len(matched_skills)

    if len(matched_skills) < 3:
        raise HTTPException(
            status_code= 403,
            detail= "skill required not enough"
        )
    
    application= Application(
        candidate= candidate,
        job= job,
        status= ApplicationStatus.accepted,
        resume_score= matched_score
    )

    await application.insert()

    return {"message": "application data successfully"}

async def get_application():
    applications= await Application.find_all(fetch_links= True).to_list()

    data= []

    for application in applications:
        data.append(
            {
                "id": str(application.id),
                "candidate_id": str(application.candidate.id),
                "job_id": str(application.job.id),
                "status": application.status,
                "score": application.resume_score
            }
        )

    return {"application": data}