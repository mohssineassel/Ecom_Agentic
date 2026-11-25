from sqlalchemy.orm import sessionmaker

from src.database.connection import engine

SessionLocal = sessionmaker(
    bind=engine,
    autoflush = False,
    autocommit = False
)

def get_db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()