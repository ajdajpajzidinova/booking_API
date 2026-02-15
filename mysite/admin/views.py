from mysite.db.models import (
    UserProfile, Country, City, Service,
    Hotel, HotelImage, Room, RoomImage, Review, Booking
)
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.username, UserProfile.user_role]

class CountryAdmin(ModelView, model=Country):
    column_list = [Country.id, Country.country_name]

class CityAdmin(ModelView, model=City):
    column_list = [City.id, City.city_name]

class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.id, Hotel.hotel_name, Hotel.hotel_stars, Hotel.city_id]

class RoomAdmin(ModelView, model=Room):
    column_list = [Room.id, Room.hotel_id, Room.room_number, Room.room_type, Room.room_status]

class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.id, Service.service_name]

class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.id, HotelImage.hotel_id, HotelImage.image_path]

class RoomImageAdmin(ModelView, model=RoomImage):
    column_list = [RoomImage.id, RoomImage.room_id, RoomImage.image_path]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.user_id, Review.hotel_id, Review.rating, Review.created_date]

class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.id, Booking.user_id, Booking.hotel_id, Booking.room_id, Booking.check_in, Booking.check_out]