from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import Room
from mysite.db.schema import RoomOutSchema, RoomInputSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

room_router = APIRouter(prefix='/rooms', tags=["Rooms"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@room_router.post('/', response_model=RoomOutSchema)
async def room_create(room: RoomInputSchema, db: Session = Depends(get_db)):
    room_db = Room(**room.dict())
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return room_db

@room_router.get('/', response_model=List[RoomOutSchema])
async def room_list(db: Session = Depends(get_db)):
    return db.query(Room).all()