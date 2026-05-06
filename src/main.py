
from src.models.template import Template, EventTemplateMap
from src.models.job import Job
from src.models.trigger import Trigger, Event
from src.core.database import engine
from sqlmodel import SQLModel, Session


if __name__ == "__main__":
    
    with Session(engine) as session:
        
        t = Template(
            name="Sign Up",
            subject="Welcome to GoofyAhh.com",
            content="""
            Hey {{username}}.\n
            Ayo, you actually did it.\n
            Welcome to goofyahh.com, the only corner of the internet where the vibes are immaculate and the brainrot is premium.
            Consider this your official invite to the circus.
            Post something goofy: Don't be shy.Touch grass: Just kidding, stay here forever.\n
            Stay goofy,\n
            The Goofy Ahh Team
            """,
        )

        session.add(t)
        session.commit()
        session.refresh(t)
    # trigger_id = create_trigger(
    #     template_id=1,
    #     sender_email="test@example.com",
    #     recipients=["a@gmail.com", "b@gmail.com"]
    # )