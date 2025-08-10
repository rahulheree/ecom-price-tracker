from sqlmodel import SQLModel, create_engine, Session
from app.helper import variables

DATABASE_URL = variables.DATABASE_URL

engine = create_engine(DATABASE_URL, echo=False)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    db = Session(engine) 
    try:
        yield db
    finally:
        db.close()