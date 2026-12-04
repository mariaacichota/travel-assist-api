from getpass import getpass
from sqlmodel import select
from app.database.connection import Base, engine, SessionLocal
from app.models.user import User
from app.core.security import hash_password

def create_user():
    Base.metadata.create_all(bind=engine)
    username = input("Usuário: ").strip()
    password = getpass("Senha: ")
    if not username or len(username) > 100 or len(password) < 8:
        print("Usuário inválido ou senha com menos de 8 caracteres.")
        return
    with SessionLocal() as db:
        if db.exec(select(User).where(User.username == username)).first():
            print("Usuário já cadastrado.")
            return
        db.add(User(username=username, password_hash=hash_password(password)))
        db.commit()
        print("Usuário criado com sucesso.")

if __name__ == "__main__":
    create_user()
