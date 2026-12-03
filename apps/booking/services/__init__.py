from apps.booking.observers import booking_email_observer
from apps.booking.repositories import (
    booking_rep,
    booking_status_rep,
    booking_to_service_rep,
    service_rep,
)
from apps.hotel_room.repositories import hotel_room_rep, room_status_rep
from apps.user.repositories import user_rep

from .booking_service import BookingService
from .service_service import ServiceService

booking_service = BookingService(
    booking_rep,
    booking_status_rep,
    booking_to_service_rep,
    hotel_room_rep,
    room_status_rep,
    user_rep,
    observers=[booking_email_observer],
)
service_service = ServiceService(service_rep)
