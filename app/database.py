from sqlmodel import SQLModel, create_engine, Session
from contextlib import contextmanager
from app.helper import variables

DATABASE_URL = variables.DATABASE_URL

engine = create_engine(DATABASE_URL, echo=False)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

@contextmanager
def get_session():
    with Session(engine) as session:
        yield session
