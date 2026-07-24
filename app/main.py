from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.databases.rss_db import init

from app.routers.candidate_router import router as candidate_router
from app.routers.job_router import router as job_router
from app.routers.application_router import router as application_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init()
    yield

app= FastAPI(title="Resume Screening System", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins= ["*"],
    allow_credentials= True,
    allow_methods= ["*"],
    allow_headers= ["*"]
)

app.include_router(candidate_router)
app.include_router(job_router)
app.include_router(application_router)