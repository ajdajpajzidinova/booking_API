from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import Country
from mysite.db.schema import CountryOutSchema, CountryInputSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

country_router = APIRouter(prefix='/countries', tags=["Countries"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@country_router.post('/', response_model=CountryOutSchema)
async def country_create(country: CountryInputSchema, db: Session = Depends(get_db)):
    country_db = Country(**country.dict())
    db.add(country_db)
    db.commit()
    db.refresh(country_db)
    return country_db

@country_router.get('/', response_model=List[CountryOutSchema])
async def country_list(db: Session = Depends(get_db)):
    return db.query(Country).all()