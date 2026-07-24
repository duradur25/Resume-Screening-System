from fastapi import APIRouter
from app.schemas.job_schema import JobCreate
from app.services.job_service import create_job, get_job

router= APIRouter(prefix="/jobs", tags=["Jobs"])

@router.post('/')
async def create_job_api(data: JobCreate):
    return await create_job(data)

@router.get('/')
async def get_job_api():
    return await get_job()