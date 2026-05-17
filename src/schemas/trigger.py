from pydantic import BaseModel
from typing import Optional

class CreateTrigger(BaseModel):
    template_id: int
    sender_email: str
    recipients: list[str]
    subject: Optional[str]