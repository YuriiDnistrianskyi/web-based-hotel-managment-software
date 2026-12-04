from django.db import transaction

from apps.booking.booking_state_factory import BookingStateFactory
from apps.booking.constants.const_booking_status import ConstBookingStatus
from apps.booking.repositories.booking_repository import BookingRepository
from apps.hotel_room.constants import ConstRoomStatus
from apps.hotel_room.models.hotel_room import HotelRoom
from apps.hotel_room.repositories.hotel_room_repository import HotelRoomRepository
from apps.hotel_room.repositories.room_status_repository import RoomStatusRepository
from apps.hotel_room.repositories.room_type_repository import RoomTypeRepository
from core.services.base_service import BaseService


class HotelRoomService(BaseService[HotelRoom]):
    def __init__(
            self, 
            hotel_room_rep: HotelRoomRepository,
            room_status_rep: RoomStatusRepository,
            room_type_rep: RoomTypeRepository,
            booking_rep: BookingRepository,
    ):
        super().__init__(hotel_room_rep)
        self.__room_status_rep = room_status_rep
        self.__room_type_rep = room_type_rep
        self.__booking_rep = booking_rep

    def get(self, **filters): #
        rooms = self._rep.get()

        if filters.get("status"):
            rooms = rooms.filter(status=self.__room_status_rep.get_by_title(filters["status"]))
        if filters.get("type"):
            rooms = rooms.filter(type=self.__room_type_rep.get_by_title(filters["type"]))
        if filters.get("capacity"):
            rooms = rooms.filter(capacity__gte=filters["capacity"])
        if filters.get("number__icontains"):
            rooms = rooms.filter(number__icontains=filters["number__icontains"])
        if filters.get("price_max"):
            rooms = rooms.filter(price__lte=filters["price_max"])

        if filters.get("check_in") and filters.get("check_out"):
            bookings = self.__booking_rep.get(
                check_in__lt=filters["check_out"],
                check_out__gt=filters["check_in"],
            )
            bookings = bookings.exclude(status__title__in=[
                    ConstBookingStatus.CANCELLED,
                    ConstBookingStatus.COMPLETED
                ]
            )
            busy_rooms = bookings.values("hotel_room_id")
            rooms = rooms.exclude(id__in=busy_rooms)

        return rooms

    @transaction.atomic
    def update(self, obj_id, **validation_data):
        obj = self._rep.get_by_id(obj_id=obj_id)
        old_image = obj.image
        new_image = validation_data.get('image')

        if new_image is False:
            validation_data['image'] = None
            new_image = None

        result = super().update(obj_id, **validation_data)

        if new_image is None or old_image and new_image and old_image != new_image:
            old_image.delete(save=False)

        return result

    @transaction.atomic
    def make_vacant(self, room_id: int):
        room = self._rep.get_by_id(obj_id=room_id)
        room.status = self.__room_status_rep.get_by_title(ConstRoomStatus.VACANT)

        bookings = self.__booking_rep.get(
            hotel_room=room,
            status__title=ConstBookingStatus.INPROGRESS
        )
        for booking in bookings:
            state = BookingStateFactory.create(booking)
            state.complet(booking=booking)

        self._rep.update(room)

    def make_occupied(self, room_id: int):
        room = self._rep.get_by_id(obj_id=room_id)
        room.status = self.__room_status_rep.get_by_title(ConstRoomStatus.OCCUPIED)
        self._rep.update(room)
    
    def make_unavailable(self, room_id: int):
        room = self._rep.get_by_id(obj_id=room_id)
        room.status = self.__room_status_rep.get_by_title(ConstRoomStatus.UNAVAILABLE)
        self._rep.update(room)
