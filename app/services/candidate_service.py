from app.models.rss_models import Candidate
from app.schemas.candidate_schema import CandidateRegister
from fastapi import HTTPException

async def register_candidate(data: CandidateRegister):
    email_exist= await Candidate.find_one(Candidate.email == data.email)
    
    if email_exist:
        raise HTTPException(
            status_code= 403,
            detail= "this email already exist"
        )

    candidate= Candidate(
        name= data.name,
        email= data.email,
        role= data.role,
        skills= data.skills
    )

    await candidate.insert()

    return{
        "message": "data candidate inserted"
    }


async def get_candidate():
    candidates= await Candidate.find_all().to_list()

    data= []

    for candidate in candidates:
        data.append({
            "id": str(candidate.id),
            "name": candidate.name,
            "email": candidate.email,
            "role": candidate.role,
            "skills": candidate.skills
        })

    return {"candidate": data}