from fastapi import APIRouter
from app.schemas.application_schema import ApplicationSubmit
from app.services.application_service import submit_application, get_application

router= APIRouter(prefix='/applications', tags=["Applications"])

@router.post('/')
async def submit_application_api(data: ApplicationSubmit):
    return await submit_application(
        candidate_id= data.candidate_id,
        job_id= data.job_id    
    )

@router.get('/')
async def get_application_api():
    return await get_application()

