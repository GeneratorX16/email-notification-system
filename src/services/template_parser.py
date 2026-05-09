from random import randint
import time
from typing import Any

from sqlmodel import Session
from src.models.inbox import Inbox
from src.core.database import engine


def template_parser(content: str, variables: dict[str, Any] | None) -> str:
    """
    Generates the textual content and replaces the placeholders with the variables available.

    Parameters
    ----------
    content : str
        The content to generate the text on. Variables are given enclosed in "{}". To escape, double ({{ or }})
    variables : dict[str, Any]
        A key value pair of variables
    Returns
    -------
    str
        The final text after replacing the placeholders with their values
    """

    variable_validator(variables)
    return content.format(**variables)


def variable_validator(variables: dict[str, Any] | None):

    if variables is None:
        return 
        
    for key, value in variables.items():
        ALLOWED_TYPES = (str, int, float, bool)

        if not isinstance(value, ALLOWED_TYPES):
            raise ValueError(
                f"Only primitive types allowed! "
                f"Received {type(value).__name__} for key '{key}'"
    )


def send_mail(sender_email: str, recipient_email: str, subject: str, content: str):
    time.sleep(randint(5, 10))

    with Session(engine) as session:
        new_email = Inbox(sender_email=sender_email, recipient_email=recipient_email, subject=subject, content=content)
        session.add(new_email)
        session.commit()

if __name__ == "__main__":
    print(template_parser("Hi, {username}", {"username": "James"}))