from sqlmodel import SQLModel, Field
from datetime import datetime, timezone

class Inbox(SQLModel, table = True):
    id: int = Field(primary_key=True, default=None)
    sender_email: str = Field()
    recipient_email: str = Field(nullable=False)
    subject: str = Field(nullable=False)
    received_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc))
    content: str = Field(nullable=False)