from datetime import datetime, timezone

from sqlmodel import Session, select

from src.models.user import User
from src.models.job import Job, JobStatus
from src.models.trigger import Trigger
from src.services.template_parser import send_mail, template_parser

from src.core.database import engine

def process_job(job_id: int):
    """
    Processes the job id.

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
        The job_id of the newly created job.
    """

    with Session(engine) as session:
        try:
            job = session.get(Job, job_id)
            
            if job is None:
                return 
            
            job.status = JobStatus.IN_PROGRESS
            job.updated_at = datetime.now(timezone.utc)

            session.add(job)
            session.commit()

            trigger = session.get(Trigger, job.trigger_id)

            user_details = session.exec(select(User).where(User.email == job.recipient_email)).first()

            if user_details is None:
                raise ValueError(f"FOUND NO USER WITH EMAIL {job.recipient_email}")
            content = template_parser(trigger.content, user_details.model_dump())
            send_mail(trigger.sender_email, job.recipient_email, trigger.subject, content)
            job.status = JobStatus.SUCCESS
        
        except Exception as e:
            job.status = JobStatus.FAILED
            job.error_message = str(e)
        
        finally:
            if job is not None:
                job.updated_at = datetime.now(timezone.utc)
                session.add(job)
                session.commit()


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
        The job_id of the newly created job.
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
