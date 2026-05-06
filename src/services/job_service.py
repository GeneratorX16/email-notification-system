from sqlmodel import Session

from models.job import Job
from src.core.database import engine

def create_job(recipient_email: str, sender_email: str, trigger_id: int):
    """
    Generates job and returns the job_id.

    Parameters
    ----------
    recipient_email : int
        The email of the recipient to send the mail
    sender_email : str
        The email id of the sender.
    trigger_id : int
        The id of the source trigger.

    Returns
    -------
    int
        The trigger_id of the newly created job.
    """
    with Session(engine) as session:
        job = Job(
            recipient_email=recipient_email,
            sender_email=sender_email,
            trigger_id=trigger_id
        )

        session.add(job)
        session.commit()
        session.refresh(job)
    return job.id