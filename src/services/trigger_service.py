from sqlmodel import Session

from src.models.template import Template
from src.models.trigger import Trigger
from src.core.database import engine

from services.job_service import create_job

def create_trigger(template_id: int, sender_email: str, recipients: list[str], subject = None) -> int:
    """
    Generates a trigger.

    Parameters
    ----------
    template_id : int
        The template to generate the content on.
    sender_email : str
        The email id of the sender.
    recipients : list[str]
        List of recipients to send the email to
    subject : str | None
        The subject of the email. Is optional
    Returns
    -------
    int
        The trigger_id of the newly created job.
    """
    with Session(engine) as session:
        template = session.get(Template, template_id)

        if not template:
            raise Exception("Template not found")

        trigger = Trigger(
            sender_email=sender_email,
            template_id=template_id,
            content=template.content,
            subject=subject or template.subject,
        )

        session.add(trigger)
        session.commit()
        session.refresh(trigger)

        for email in recipients:
            create_job(email, sender_email, trigger.id)
    return trigger.id


