from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import Service
from mysite.db.schema import ServiceOutSchema, ServiceInputSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

service_router = APIRouter(prefix='/services', tags=["Services"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@service_router.post('/', response_model=ServiceOutSchema)
async def service_create(service: ServiceInputSchema, db: Session = Depends(get_db)):
    service_db = Service(**service.dict())
    db.add(service_db)
    db.commit()
    db.refresh(service_db)
    return service_db

@service_router.get('/', response_model=List[ServiceOutSchema])
async def service_list(db: Session = Depends(get_db)):
    return db.query(Service).all()