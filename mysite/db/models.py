from sqlalchemy import Integer, String, Date, Enum, ForeignKey, Text, Boolean, DateTime, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship, DeclarativeBase
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime


class Base(DeclarativeBase):
    pass


hotel_service_association = Table(
    "hotel_service_m2m",
    Base.metadata,
    Column("hotel_id", ForeignKey("hotel.id"), primary_key=True),
    Column("service_id", ForeignKey("service.id"), primary_key=True),)


class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'


class RoomTypeChoices(str, PyEnum):
    lux = 'Люкс'
    semi_lux = 'Полулюкс'
    family = 'Семейный'
    economy = 'Эконом'
    single = 'Одноместный'


class RoomStatusChoices(str, PyEnum):
    busy = 'Занят'
    booked = 'Забронирован'
    free = 'Свободен'



class Country(Base):
    __tablename__ = 'country'
    id: Mapped[int] = mapped_column(primary_key=True)
    country_name: Mapped[str] = mapped_column(String(40), unique=True)
    country_image: Mapped[str] = mapped_column(String)  # В SQL храним путь к файлу

    hotels: Mapped[List["Hotel"]] = relationship(back_populates="country")


class City(Base):
    __tablename__ = 'city'
    id: Mapped[int] = mapped_column(primary_key=True)
    city_name: Mapped[str] = mapped_column(String(100))
    city_image: Mapped[str] = mapped_column(String)

    hotels: Mapped[List["Hotel"]] = relationship(back_populates="city")


class UserProfile(Base):
    __tablename__ = 'user_profile'
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String, unique=True)
    first_name: Mapped[Optional[str]] = mapped_column(String(50))
    last_name: Mapped[Optional[str]] = mapped_column(String(50))
    age: Mapped[Optional[int]] = mapped_column(Integer)  # Валидация обычно на уровне Pydantic
    user_image: Mapped[Optional[str]] = mapped_column(String)
    phone_number: Mapped[Optional[str]] = mapped_column(String)
    user_role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    registered_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey('country.id'))

    reviews: Mapped[List["Review"]] = relationship(back_populates="user")
    bookings: Mapped[List["Booking"]] = relationship(back_populates="user")


class Service(Base):
    __tablename__ = 'service'
    id: Mapped[int] = mapped_column(primary_key=True)
    service_name: Mapped[str] = mapped_column(String(50))
    service_image: Mapped[str] = mapped_column(String)

    hotels: Mapped[List["Hotel"]] = relationship(
        secondary=hotel_service_association, back_populates="services"
    )


class Hotel(Base):
    __tablename__ = 'hotel'
    id: Mapped[int] = mapped_column(primary_key=True)
    hotel_name: Mapped[str] = mapped_column(String(60))
    street: Mapped[str] = mapped_column(String(100))
    postal_code: Mapped[int] = mapped_column(Integer)
    hotel_stars: Mapped[int] = mapped_column(Integer)  # Можно добавить CheckConstraint для 1-5
    descriptions: Mapped[str] = mapped_column(Text)

    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))

    country: Mapped["Country"] = relationship(back_populates="hotels")
    city: Mapped["City"] = relationship(back_populates="hotels")
    services: Mapped[List["Service"]] = relationship(
        secondary=hotel_service_association, back_populates="hotels"
    )
    images: Mapped[List["HotelImage"]] = relationship(back_populates="hotel")
    rooms: Mapped[List["Room"]] = relationship(back_populates="hotel")


class HotelImage(Base):
    __tablename__ = 'hotel_image'
    id: Mapped[int] = mapped_column(primary_key=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    image_path: Mapped[str] = mapped_column(String)

    hotel: Mapped["Hotel"] = relationship(back_populates="images")


class Room(Base):
    __tablename__ = 'room'
    id: Mapped[int] = mapped_column(primary_key=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_number: Mapped[int] = mapped_column(Integer)
    price: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[RoomTypeChoices] = mapped_column(Enum(RoomTypeChoices))
    room_status: Mapped[RoomStatusChoices] = mapped_column(Enum(RoomStatusChoices))

    hotel: Mapped["Hotel"] = relationship(back_populates="rooms")
    images: Mapped[List["RoomImage"]] = relationship(back_populates="room")


class RoomImage(Base):
    __tablename__ = 'room_image'
    id: Mapped[int] = mapped_column(primary_key=True)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    image_path: Mapped[str] = mapped_column(String)

    room: Mapped["Room"] = relationship(back_populates="images")


class Review(Base):
    __tablename__ = 'review'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    rating: Mapped[int] = mapped_column(Integer)
    descriptions: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped["UserProfile"] = relationship(back_populates="reviews")


class Booking(Base):
    __tablename__ = 'booking'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped["UserProfile"] = relationship(back_populates="bookings")