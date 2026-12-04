"""Cria dois usuários e reservas fictícias para testes autorizados locais."""
from getpass import getpass
from sqlmodel import select
from app.database.connection import Base, engine, SessionLocal
from app.models.user import User
from app.models.reservation import Reservation
from app.core.security import hash_password

def main():
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        for name, destination in [('pentest_alice','Gramado'),('pentest_bob','Lisboa')]:
            user=db.exec(select(User).where(User.username==name)).first()
            if user is None:
                password=getpass(f'Senha de teste para {name}: ')
                if len(password)<8: raise ValueError('Mínimo de 8 caracteres')
                user=User(username=name,password_hash=hash_password(password)); db.add(user); db.commit(); db.refresh(user)
            item=db.exec(select(Reservation).where(Reservation.owner_id==user.id, Reservation.destination==destination)).first()
            if item is None:
                item=Reservation(owner_id=user.id,destination=destination); db.add(item); db.commit(); db.refresh(item)
            print(f'{name}: reserva {item.id}')

if __name__=='__main__': main()
