from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import Booking
from mysite.db.schema import BookingOutSchema, BookingInputSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

booking_router = APIRouter(prefix='/bookings', tags=["Bookings"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@booking_router.post('/', response_model=BookingOutSchema)
async def booking_create(booking: BookingInputSchema, db: Session = Depends(get_db)):
    booking_db = Booking(**booking.dict())
    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db


@booking_router.get('/', response_model=List[BookingOutSchema])
async def booking_list(db: Session = Depends(get_db)):
    return db.query(Booking).all()


@booking_router.get('/{booking_id}/', response_model=BookingOutSchema)
async def booking_detail(booking_id: int, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking_db:
        raise HTTPException(status_code=400, detail="Бронирование не найдено")
    return booking_db


@booking_router.delete('/{booking_id}/', response_model=dict)
async def booking_delete(booking_id: int, db: Session = Depends(get_db)):
    booking_db = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking_db:
        raise HTTPException(status_code=400, detail="Бронирование не найдено")
    db.delete(booking_db)
    db.commit()
    return {"message": "Бронирование удалено"}