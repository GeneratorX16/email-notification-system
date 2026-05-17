from fastapi.routing import APIRouter
from fastapi import Query
from typing import Annotated

from sqlmodel import Session, select

from src.models.job import Job
from src.core.database import SessionDep

router = APIRouter(prefix="/job")


@router.get("/")
def get_jobs_for_trigger(
    trigger_id: int,
    page: Annotated[int, Query(gte=1)] = 1, 
    page_size: Annotated[int, Query(gte=10)] = 10, 
    session: Session = SessionDep
    ):
    query = select(Job).where(Job.trigger_id == trigger_id).limit(page_size).offset((page-1)*page_size)
    results = session.exec(query).all()
    return results


@router.get("/{job_id}")
def get_job(
    job_id: int,
    session: Session = SessionDep
    ):
    
    job = session.get(Job, job_id)

    return job
