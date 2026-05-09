from sqlmodel import SQLModel, Field


class User(SQLModel, table = True):
    id: int = Field(primary_key=True, default=None)
    username: str = Field(unique=True)
    first_name: str = Field(nullable=False)
    last_name: str = Field(nullable=False)
    email: str = Field(nullable=False)