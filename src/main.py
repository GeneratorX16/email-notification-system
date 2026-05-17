from fastapi import FastAPI
from sqlmodel import SQLModel
from contextlib import asynccontextmanager

from src.core.database import engine

from src.models.inbox import Inbox 
from src.models.job import Job
from src.models.template import Template, EventTemplateMap
from src.models.trigger import Trigger, Event
from src.models.user import User

from src.api.routes.trigger import router as TriggerRouter
from src.api.routes.job import router as JobRouter


def setup_db():
    SQLModel.metadata.create_all(engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(TriggerRouter)
app.include_router(JobRouter)


