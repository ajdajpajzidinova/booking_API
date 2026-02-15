from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import Hotel
from mysite.db.schema import HotelInputSchema, HotelOutSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

hotel_router = APIRouter(prefix='/hotel', tags=["Hotels"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@hotel_router.post('/', response_model=HotelOutSchema)
async def hotel_create(hotel: HotelInputSchema, db: Session = Depends(get_db)):
    hotel_db = Hotel(**hotel.dict())
    db.add(hotel_db)
    db.commit()
    db.refresh(hotel_db)
    return hotel_db

@hotel_router.get('/', response_model=List[HotelOutSchema])
async def hotel_list(db: Session = Depends(get_db)):
    return db.query(Hotel).all()

@hotel_router.get('/{hotel_id}/', response_model=HotelOutSchema)
async def hotel_detail(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(status_code=400, detail="Отель не найден")
    return hotel_db

@hotel_router.put('/{hotel_id}/', response_model=dict)
async def hotel_update(hotel_id: int, hotel: HotelInputSchema, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(status_code=400, detail="Отель не найден")
    for key, value in hotel.dict().items():
        setattr(hotel_db, key, value)
    db.commit()
    return {"message": "Отель обновлен"}

@hotel_router.delete('/{hotel_id}/', response_model=dict)
async def hotel_delete(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_db:
        raise HTTPException(status_code=400, detail="Отель не найден")
    db.delete(hotel_db)
    db.commit()
    return {"message": "Отель удален"}