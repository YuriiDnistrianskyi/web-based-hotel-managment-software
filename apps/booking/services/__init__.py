from .email_service import EmailService
from .email_template_service import EmailTemplateService
from .service_service import ServiceService

email_service = EmailService()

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
