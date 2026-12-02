from apps.booking.services import booking_service
from apps.dashboard.services.statistic_service import StatisticService
from apps.hotel_room.services import hotel_room_service

statistic_service = StatisticService(
  booking_service=booking_service,
  hotel_room_service=hotel_room_service
)
