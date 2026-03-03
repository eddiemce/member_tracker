import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# For Vercel serverless, use /tmp directory (writable)
# For local development, use project directory
if os.getenv("VERCEL"):
    DB_DIR = Path("/tmp")
else:
    BASE_DIR = Path(__file__).resolve().parent
    DB_DIR = BASE_DIR

DB_PATH = DB_DIR / "member_tracker.db"

SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

