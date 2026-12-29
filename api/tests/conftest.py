import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from api.database import session_connect
from api.main import app
from api.models.base import Base
from api.models.categories import Category
from api.models.homes import Home
from api.models.users import User

test_engine = create_engine(os.environ["TEST_DB_URL"])
TestSession = sessionmaker(test_engine)


@pytest.fixture
def db():
    with TestSession() as s:
        yield s


@pytest.fixture(scope="session", autouse=True)
def crear_tablas():
    Base.metadata.create_all(test_engine)
    yield
    Base.metadata.drop_all(test_engine)


@pytest.fixture
def client():
    def get_db_de_prueba():
        with TestSession.begin() as s:
            yield s

    app.dependency_overrides[session_connect] = get_db_de_prueba
    yield TestClient(app)
    app.dependency_overrides.clear()

    with test_engine.begin() as conn:
        for tabla in reversed(Base.metadata.sorted_tables):
            conn.execute(tabla.delete())


@pytest.fixture
def user(db):
    hogar = Home(name="España")
    db.add(hogar)
    db.flush()

    usuario = User(name="Walther", home_id=hogar.id)
    db.add(usuario)
    db.commit()

    return usuario


@pytest.fixture
def category(db):
    categoria = Category(name="Fritangas")
    db.add(categoria)
    db.commit()

    return categoria


@pytest.fixture
def home(db):
    hogar = Home(name="Colombia")
    db.add(hogar)
    db.commit()

    return hogar
