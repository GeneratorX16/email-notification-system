
from src.models.user import User
from src.core.queue import queue
from src.services.trigger_service import create_trigger
from src.models.template import Template, EventTemplateMap
from src.models.job import Job
from src.models.trigger import Trigger, Event
from src.core.database import engine
from sqlmodel import SQLModel, Session

user_list = [
    User(
        username="johndoe",
        first_name="John",
        last_name="Doe",
        email="john.doe@example.com"
    ),
    User(
        username="janesmith",
        first_name="Jane",
        last_name="Smith",
        email="jane.smith@example.com"
    ),
    User(
        username="mikebrown",
        first_name="Mike",
        last_name="Brown",
        email="mike.brown@example.com"
    ),
    User(
        username="alicejohnson",
        first_name="Alice",
        last_name="Johnson",
        email="alice.johnson@example.com"
    ),
]



if __name__ == "__main__":
    # with Session(engine) as session:

    #     for user in user_list:
    #         session.add(user)
    #         session.commit()
    #         session.refresh(user)
    create_trigger(
        template_id=1,
        sender_email="test@company.com",
        recipients=[
            'mike.brown@example.com',
            'alice.johnson@example.com',
            'jane.smith@example.com'
        ],
        queue = queue
    )