from sqlmodel import SQLModel, Session, create_engine

DB_URL = "postgresql+psycopg2://admin:admin123@localhost:15432/my_lab_db"

engine = create_engine(DB_URL, echo=True)

def get_session():
    with Session(engine) as session:
        yield session