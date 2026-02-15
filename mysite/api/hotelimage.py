from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import HotelImage
from mysite.db.schema import HotelImageOutSchema, HotelImageInputSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

hotelimage_router = APIRouter(prefix='/hotel_images', tags=["Hotel Images"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@hotelimage_router.post('/', response_model=HotelImageOutSchema)
async def hotel_image_create(image: HotelImageInputSchema, db: Session = Depends(get_db)):
    image_db = HotelImage(**image.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db

@hotelimage_router.get('/{hotel_id}/', response_model=List[HotelImageOutSchema])
async def hotel_image_list(hotel_id: int, db: Session = Depends(get_db)):
    return db.query(HotelImage).filter(HotelImage.hotel_id == hotel_id).all()