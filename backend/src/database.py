from sqlmodel import create_engine, Session
from .config import settings


# Create the database engine
# For SQLite, add special configuration to allow multi-threaded access
if settings.DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False},
        echo=False,
    )
else:
    engine = create_engine(settings.DATABASE_URL)


def get_session():
    with Session(engine) as session:
        yield session