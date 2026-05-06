from typing import Optional

from datetime import datetime, timezone
from sqlmodel import Field, SQLModel


class Event(SQLModel,table=True):
    id: int = Field(default=None, primary_key=True)
    name: str = Field(max_length=50, nullable=False)
    description: Optional[str] = Field(max_length=300)

class Trigger(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    sender_email: str = Field(max_length=320, nullable=False)
    template_id: int = Field(index=True, foreign_key="template.id")
    payload: Optional[str] = Field(default=None)  

    subject: str = Field(nullable=False) # acts like a snapshot in case template edited
    content: str = Field(nullable=False) # acts like a snapshot in case template edited

    created_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc))
