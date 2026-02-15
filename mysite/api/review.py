from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import Review
from mysite.db.schema import ReviewOutSchema, ReviewInputSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

review_router = APIRouter(prefix='/reviews', tags=["Reviews"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post('/', response_model=ReviewOutSchema)
async def review_create(review: ReviewInputSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.get('/{hotel_id}/', response_model=List[ReviewOutSchema])
async def review_list(hotel_id: int, db: Session = Depends(get_db)):
    return db.query(Review).filter(Review.hotel_id == hotel_id).all()