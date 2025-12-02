# db.py
from sqlmodel import SQLModel, create_engine, Session

# SQLite database file
DATABASE_URL = "sqlite:///students.db"

# Create a database engine (connection to the DB)
engine = create_engine(DATABASE_URL, echo=True)
# echo=True prints SQL queries → very useful for learning

def create_db_and_tables():
    """
    Creates all database tables defined in SQLModel models that have table=True.
    This runs once at startup.
    """
    SQLModel.metadata.create_all(engine)

def get_session():
    """
    Dependency for FastAPI routes.
    Creates a new database session for each request and closes it automatically.
    """
    with Session(engine) as session:
        yield session
