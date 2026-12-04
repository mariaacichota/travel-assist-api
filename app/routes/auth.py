from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from fastapi import Form
from sqlmodel import Session, select
from app.database.connection import get_db
from app.models.user import User
from app.schemas.auth import Token, LoginRequest
from app.core.security import verify_password, create_access_token, hash_password

router = APIRouter(prefix="/auth", tags=["Authentication"])
DUMMY_HASH = hash_password("unused-authentication-placeholder")

@router.post("/token", response_model=Token, summary="Autenticar usuário", responses={401:{"description":"Credenciais inválidas"},429:{"description":"Limite de requisições excedido"}})
def login(form_data: Annotated[LoginRequest, Form()], db: Session = Depends(get_db)):
    user = db.exec(select(User).where(User.username == form_data.username)).first()
    valid = verify_password(form_data.password.get_secret_value(), user.password_hash if user else DUMMY_HASH)
    if user is None or not valid:
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos", headers={"WWW-Authenticate": "Bearer"})
    return Token(access_token=create_access_token(user.username), token_type="bearer")
