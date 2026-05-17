from sqlmodel import Session, create_engine, SQLModel
from typing import Annotated
from fastapi import Depends

engine = create_engine("sqlite:///db.sqlite", echo=True)


def get_db():
    with Session(engine) as session:
        yield session


SessionDep = Depends(get_db)