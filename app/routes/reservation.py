from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.core.security import get_current_user
from app.database.connection import get_db
from app.models.user import User
from app.models.reservation import Reservation
from app.schemas.reservation import ReservationRequest, ReservationResponse

router = APIRouter(prefix='/reservations', tags=['Reservations'])

@router.post('', response_model=ReservationResponse, status_code=201)
def create_reservation(body: ReservationRequest, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = Reservation(owner_id=user.id, destination=body.destination)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get('/{reservation_id}', response_model=ReservationResponse, summary='Consultar reserva própria', responses={401:{'description':'Token inválido'},404:{'description':'Reserva inexistente ou não autorizada'}})
def get_reservation(reservation_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.exec(select(Reservation).where(Reservation.id == reservation_id, Reservation.owner_id == user.id)).first()
    if item is None:
        raise HTTPException(404, 'Reserva não encontrada')
    return item
