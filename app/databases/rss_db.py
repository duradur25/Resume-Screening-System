from pymongo import AsyncMongoClient
from beanie import init_beanie
from dotenv import load_dotenv
import os
from app.models.rss_models import Candidate, Job, Application

load_dotenv()

async def init():
    client= AsyncMongoClient(os.getenv("DB_URL"))

    await init_beanie(database=client.coba_aja, document_models=[Candidate, Job, Application])