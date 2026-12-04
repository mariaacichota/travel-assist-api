from sqlmodel import SQLModel, Field

class Reservation(SQLModel, table=True):
    __tablename__ = 'reservations'
    id: int | None = Field(default=None, primary_key=True)
    owner_id: int = Field(foreign_key='users.id', index=True)
    destination: str
    status: str = 'pending'
