from sqlalchemy import create_engine, text
from src.config.settings import settings


engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)

def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version()"))
            print("connected seccussefully")
            print(result.scalar())

    except Exception as e:

        print(f"Database connection failed . {e}")