from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import RoomImage
from mysite.db.schema import RoomImageOutSchema, RoomImageInputSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

roomimage_router = APIRouter(prefix='/room_images', tags=["Room Images"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@roomimage_router.post('/', response_model=RoomImageOutSchema)
async def room_image_create(image: RoomImageInputSchema, db: Session = Depends(get_db)):
    image_db = RoomImage(**image.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db