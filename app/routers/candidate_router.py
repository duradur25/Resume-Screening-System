from fastapi import APIRouter, UploadFile
from app.schemas.candidate_schema import CandidateRegister
from app.services.candidate_service import register_candidate, get_candidate

router= APIRouter(prefix="/candidates", tags=["Candidates"])

@router.post('/')
async def register_candidate_api(data: CandidateRegister):
    return await register_candidate(data)

@router.get('/')
async def get_candidate_api():
    return await get_candidate()

