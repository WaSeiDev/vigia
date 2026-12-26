import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

database_url = os.environ["DATABASE_URL"]

engine = create_engine(database_url, echo=True)

SessionLocal = sessionmaker(engine)


def session_connect():
    with SessionLocal.begin() as s:
        yield s
