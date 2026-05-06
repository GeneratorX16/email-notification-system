from sqlmodel import create_engine,SQLModel

engine = create_engine("sqlite:///db.sqlite", echo=True)
