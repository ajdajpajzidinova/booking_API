from fastapi import APIRouter, HTTPException, Depends
from mysite.db.models import UserProfile
from mysite.db.schema import UserProfileOutSchema, RegisterSchema
from mysite.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List

user_router = APIRouter(prefix='/users', tags=["Users"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_router.post('/', response_model=UserProfileOutSchema)
async def user_create(user: RegisterSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db


@user_router.get('/', response_model=List[UserProfileOutSchema])
async def user_list(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()


@user_router.get('/{user_id}/', response_model=UserProfileOutSchema)
async def user_detail(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(status_code=400, detail="Пользователь не найден")

    return user_db


@user_router.put('/{user_id}/', response_model=dict)
async def user_update(user_id: int, user: RegisterSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(status_code=400, detail="Пользователь не найден")

    for key, value in user.dict().items():
        setattr(user_db, key, value)

    db.commit()
    db.refresh(user_db)

    return {"message": "Пользователь обновлен"}


@user_router.delete('/{user_id}/', response_model=dict)
async def user_delete(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(status_code=400, detail="Пользователь не найден")

    db.delete(user_db)
    db.commit()

    return {"message": "Пользователь удален"}
