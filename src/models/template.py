from typing import Optional
from datetime import datetime, timezone
from sqlmodel import Field, SQLModel, create_engine

class Template(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)

    name: str = Field(max_length=200)
    content: str = Field(nullable=False)
    subject: str = Field(nullable=False)
    
    created_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc))
    
class EventTemplateMap(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    event_id: int = Field(index=True,foreign_key="event.id")
    template_id: int = Field(index=True, foreign_key="template.id")