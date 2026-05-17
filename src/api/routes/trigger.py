from fastapi.routing import APIRouter
from fastapi import Query
from typing import Annotated

from sqlmodel import Session, select

from src.models.trigger import Trigger
from src.core.database import SessionDep

from src.schemas.trigger import CreateTrigger

from src.services.trigger_service import create_trigger

router = APIRouter(prefix="/trigger")


@router.get("/{id}")
def get_trigger(id: int, session: Session = SessionDep):
    trigger = session.get(Trigger, id)
    return trigger


@router.get("/")
def get_triggers(
    page: Annotated[int, Query(gte=1)] = 1, 
    page_size: Annotated[int, Query(gte=10)] = 10, 
    session: Session = SessionDep
    ):
    query = select(Trigger).limit(page_size).offset((page_size-1)*page)
    results = session.exec(query).all()
    return results


@router.post("/")
def generate_trigger(
    trigger: CreateTrigger
    ):
    
    trigger_id = create_trigger(
        sender_email=trigger.sender_email,
        recipients=trigger.recipients,
        subject=trigger.subject,
        template_id=trigger.template_id
    )

    return trigger_id
