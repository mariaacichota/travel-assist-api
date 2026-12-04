from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool
from app.core.config import DATABASE_URL
engine = create_engine(DATABASE_URL, connect_args={'check_same_thread': False} if DATABASE_URL.startswith('sqlite') else {}, **({'poolclass': StaticPool} if DATABASE_URL == 'sqlite://' else {}))
Base = SQLModel

def SessionLocal():
    return Session(engine)

def get_db():
    with SessionLocal() as session:
        yield session
