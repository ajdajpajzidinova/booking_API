from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime
from .models import RoleChoices, RoomTypeChoices, RoomStatusChoices


class RegisterSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    user_role: RoleChoices
    country_id: Optional[int]


class LoginSchema(BaseModel):
    username: str
    password: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    age: Optional[int]
    phone_number: Optional[str]
    user_role: RoleChoices
    registered_date: datetime


class CountryInputSchema(BaseModel):
    country_name: str
    country_image: str


class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: str


class CityInputSchema(BaseModel):
    city_name: str
    city_image: str


class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str


class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: str


class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str


class HotelInputSchema(BaseModel):
    hotel_name: str
    country_id: int
    city_id: int
    street: str
    postal_code: int
    hotel_stars: int
    descriptions: str


class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    country_id: int
    city_id: int
    street: str
    postal_code: int
    hotel_stars: int
    descriptions: str


class HotelImageInputSchema(BaseModel):
    hotel_id: int
    hotel_images: str


class HotelImageOutSchema(BaseModel):
    id: int
    hotel_id: int
    hotel_images: str


class RoomInputSchema(BaseModel):
    hotel_id: int
    room_number: int
    price: int
    room_type: RoomTypeChoices
    room_status: RoomStatusChoices


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    price: int
    room_type: RoomTypeChoices
    room_status: RoomStatusChoices


class RoomImageInputSchema(BaseModel):
    room_id: int
    room_images: str


class RoomImageOutSchema(BaseModel):
    id: int
    room_id: int
    room_images: str


class ReviewInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    rating: int
    descriptions: str


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    rating: int
    descriptions: str
    created_date: datetime


class BookingInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date


class BookingOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date
    created_date: datetime