import sqlmodel
from sqlmodel import SQLModel, Session
import timescaledb
import time

from .config import DATABASE_URL,DB_TIMEZONE

if DATABASE_URL == "":
    raise NotImplementedError("DATABASE_URL is not set")


engine = sqlmodel.create_engine(DATABASE_URL, echo=True)

def init_db():
    """Initialize database with retry logic to wait for PostgreSQL to be ready."""
    print("creating database ")
    max_retries = 30
    retry_delay = 1  # seconds
    
    for attempt in range(max_retries):
        try:
            SQLModel.metadata.create_all(engine)
            print("Database initialized successfully")
            return
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Attempt {attempt + 1}/{max_retries}: Failed to connect to database. Retrying in {retry_delay}s...")
                print(f"Error: {str(e)[:100]}")  # Print first 100 chars of error
                time.sleep(retry_delay)
            else:
                print(f"Failed to initialize database after {max_retries} attempts")
                raise
    #print("creating Hypertable ")
    #timescaledb.metadata.create_all(engine)


def get_Session():
    with Session(engine) as session:
        yield session