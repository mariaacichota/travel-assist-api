from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.connection import Base, engine
from app.models.user import User
from app.routes import auth, health, prediction

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="TravelAssist API", description="Atendimento ao cliente no setor de turismo e reservas.", version="1.0.0", lifespan=lifespan)
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(prediction.router)
