from django.db.models import Count, Sum

from apps.booking.constants import ConstBookingStatus
from apps.booking.services import BookingService
from apps.hotel_room.services import HotelRoomService


class StatisticService:
    def __init__(
        self,
        booking_service: BookingService,
        hotel_room_service: HotelRoomService
    ):
        self.__booking_service = booking_service
        self.__room_service = hotel_room_service

        self.functions = {
            'total_revenue': self.get_revenue,
            'total_bookings': self.get_total_bookings,
            'total_completed_bookings': self.get_completed_bookings,
            'popular_room_type': self.get_most_popular_room_type,
            'room_type_distribution': self.get_room_type_distribution
        }

    def get_statistic(self, start_date: str|None=None, end_date: str|None=None) -> dict:
        statistic = {}

        date_filters = {}
        if start_date:
            date_filters['check_in__gte'] = start_date
        if end_date:
            date_filters['check_out__lte'] = end_date

        for key, func in self.functions.items():
            statistic[key] = func(
                **date_filters
            )

        return statistic
    
    def get_revenue(self, **date_filters) -> float:
        bookings = self.__booking_service.get(
            **date_filters,
            status__title=ConstBookingStatus.COMPLETED
        )

        return bookings.aggregate(total=Sum('price')).get('total', 0)

    def get_total_bookings(self, **date_filters) -> int:
        return self.__booking_service.get(
            **date_filters
        ).count()

    def get_completed_bookings(self, **date_filters):
        return self.__booking_service.get(
            **date_filters,
            status__title=ConstBookingStatus.COMPLETED
        ).count()

    def get_most_popular_room_type(self, **date_filters) -> str | None:
        result = self.__booking_service.get(
            **date_filters
        ).values(
            'hotel_room__type__title'
        ).annotate(
            total=Count('id')
        ).order_by('-total').first()

        return result['hotel_room__type__title'] if result else None

    def get_room_type_distribution(self, **date_filters) -> list:
        bookings = self.__booking_service.get(
            **date_filters
        )
        total = bookings.count()
        result = list(bookings
            .values(
                'hotel_room__type__title'
            ).annotate(
                bookings_count=Count('id')
            )
        )

        for item in result:
            item['percentage'] = round((item['bookings_count'] * 100) / total)

        return result
    
