import os
os.environ['SECRET_KEY'] = 'test-only-key-' * 5
os.environ['DATABASE_URL'] = 'sqlite://'
os.environ['ENABLE_DOCS'] = 'true'
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session, create_engine
from app.database.connection import get_db
from app.models.user import User
from app.core.security import hash_password, create_access_token
from main import create_app

@pytest.fixture
def client():
    engine = create_engine('sqlite://', connect_args={'check_same_thread':False}, poolclass=StaticPool)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as db:
        db.add_all([User(username='alice', password_hash=hash_password('password-alice')), User(username='bob', password_hash=hash_password('password-bob'))])
        db.commit()
    def override():
        with Session(engine) as db:
            yield db
    app = create_app()
    app.dependency_overrides[get_db] = override
    with TestClient(app) as c:
        yield c
    engine.dispose()

@pytest.fixture
def headers():
    return lambda username: {'Authorization': 'Bearer ' + create_access_token(username)}
