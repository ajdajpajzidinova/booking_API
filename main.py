from fastapi import FastAPI
from mysite.api import users
from mysite.api import booking
from mysite.api import city
from mysite.api import country
from mysite.api import hotel
from mysite.api import hotelimage
from mysite.api import review
from mysite.api import room
from mysite.api import roomimage
from mysite.api import service

import uvicorn

hotel_app = FastAPI(title='BookingFast')

hotel_app.include_router(users.user_router)
hotel_app.include_router(hotel.hotel_router)
hotel_app.include_router(room.room_router)
hotel_app.include_router(city.city_router)
hotel_app.include_router(country.country_router)
hotel_app.include_router(booking.booking_router)
hotel_app.include_router(review.review_router)

hotel_app.include_router(service.service_router)

if __name__ == '__main__':
    uvicorn.run(hotel_app, host='127.0.0.1', port=8000)