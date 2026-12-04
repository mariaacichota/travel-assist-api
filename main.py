import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.database.connection import Base, engine
from app.routes import auth, health, prediction, reservation, classification
from app.core.middleware import LoginRateLimiter, SecurityHeaders

@asynccontextmanager
async def lifespan(app):
    Base.metadata.create_all(bind=engine)
    yield

def create_app():
    docs = os.getenv('ENABLE_DOCS', 'true').lower() == 'true'
    app = FastAPI(title='TravelAssist API', version='4.0.0', description='API de atendimento de turismo e reservas. Autentique-se com /auth/token; use o Bearer JWT para classificar intenções em /classify e acessar apenas suas próprias reservas.', lifespan=lifespan, docs_url='/docs' if docs else None, redoc_url='/redoc' if docs else None, openapi_url='/openapi.json' if docs else None)
    for router in (health.router, auth.router, prediction.router, reservation.router, classification.router):
        app.include_router(router)
    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        return JSONResponse(status_code=422, content={'detail': [{'loc': list(e['loc']), 'type': e['type'], 'msg': e['msg']} for e in exc.errors()]})
    app.add_middleware(LoginRateLimiter)
    app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:3000', 'http://localhost:4200'], allow_credentials=False, allow_methods=['GET','POST'], allow_headers=['Authorization','Content-Type'])
    app.add_middleware(SecurityHeaders)
    return app

app = create_app()
