from typing import Annotated, Optional

from enum import Enum
from datetime import datetime, timezone
from sqlmodel import Field, Session, SQLModel

class JobStatus(str, Enum):
    WAITING = "WAITING"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED="FAILED"

class Job(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    recipient_email: str = Field(max_length=320, nullable=False)
    sender_email: str = Field(max_length=320, nullable=False)
    trigger_id: int = Field(index=True, foreign_key="trigger.id")

    status: JobStatus = Field(default=JobStatus.WAITING)
    
    created_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc))
    error_message: Optional[str] = Field(default=None)
