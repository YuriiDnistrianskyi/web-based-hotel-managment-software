from datetime import date
from decimal import Decimal

from django.db import transaction

from apps.booking.booking_state_factory import BookingStateFactory
from apps.booking.calculators.calculator_manager import CalculatorManager
from apps.booking.constants import ConstBonuses, ConstBookingEvent, ConstBookingStatus
from apps.booking.exceptions import BookingExistsException, InsufficientDataException
from apps.booking.models.booking import Booking
from apps.booking.observers import IBookingObserver
from apps.booking.repositories.booking_status_repository import BookingStatusRepository
from apps.booking.repositories.booking_to_service_repository import (
    BookingToServiceRepository,
)
from apps.hotel_room.constants import ConstRoomStatus
from apps.hotel_room.models.hotel_room import HotelRoom
from apps.hotel_room.repositories import RoomStatusRepository
from apps.hotel_room.repositories.hotel_room_repository import HotelRoomRepository
from apps.user.repositories import UserRepository
from core.base_repository import BaseRepository
from core.base_service import BaseService
from core.email import EmailTemplateService


class BookingService(BaseService[Booking]):
    def __init__(self, 
        rep: BaseRepository, 
        booking_status_rep: BookingStatusRepository, 
        booking_to_service_rep: BookingToServiceRepository,
        hotel_room_rep: HotelRoomRepository,
        hotel_room_status_rep: RoomStatusRepository,
        user_rep: UserRepository,
        observers: list[IBookingObserver]
    ):
        super().__init__(rep)
        self._booking_status_rep = booking_status_rep
        self._booking_to_service_rep = booking_to_service_rep
        self._hotel_room_rep = hotel_room_rep
        self._hotel_room_status_rep = hotel_room_status_rep
        self._user_rep = user_rep
        self._observers = observers

    def get(self, **filters):
        services = filters.pop('cf_services', [])
        bookings = super().get(**filters)
        if services:
            for service_id in services:
                bookings = bookings.filter(services__id=service_id)
        return bookings

    def get_related(self, **filters):
        bookings = super().get(**filters)
        return bookings.select_related("hotel_room", "hotel_room__type", "status") #?

    @transaction.atomic
    def create(self, **validation_data):
        user_id = validation_data.get('user_id')
        customer_email = validation_data.get('customer_email')
        customer_name = validation_data.get('customer_name')
        check_in = validation_data.get('check_in')
        check_out = validation_data.get('check_out')
        number_of_guests = validation_data.get('number_of_guests')
        hotel_room = validation_data.get('hotel_room')

        # Check other bookings
        busy_booking = self._rep.get(
            status__title__in=[ConstBookingStatus.CONFIRMED, ConstBookingStatus.INPROGRESS],
            check_in__lt=check_out,
            check_out__gt=check_in,
            hotel_room__id=hotel_room.id
        )

        if busy_booking.exists():
            raise BookingExistsException("This room is already booked for there dates")

        # Check user_id
        if user_id:
            user = self._user_rep.get_by_id(user_id)
            validation_data['customer_email'] = user.email
            validation_data['customer_name'] = f'{user.last_name} {user.first_name}'
        elif not user_id and not customer_email and not customer_name:
            raise InsufficientDataException('Insufficient data for booking')

        # Service
        services = validation_data.pop('services', [])
        validation_data['status'] = self._booking_status_rep.get_by_title(ConstBookingStatus.CONFIRMED)
        validation_data['price'] = self.calculate(
            services=services, 
            hotel_room_id=hotel_room.id,
            dates=(check_in, check_out),
            number_of_guests=number_of_guests
        )
        result = super().create(**validation_data)

        additional_data = {
                'check_in': check_in,
                'check_out': check_out,
                'number_of_guests': number_of_guests
            }
        for service in services:
            price = CalculatorManager.calculate(service=service, **additional_data)
            self._booking_to_service_rep.create(
                booking=result,
                service=service,
                price=price
            )

        transaction.on_commit(
            lambda: self.notify_observers(result, ConstBookingEvent.CREATED)
        )

        return result

    @transaction.atomic
    def update(self, obj_id, **validation_data):
        obj = self._rep.get_by_id(obj_id)

        check_in = validation_data.get("check_in", obj.check_in)
        check_out = validation_data.get("check_out", obj.check_out)

        busy_bookings = self._rep.get(
            status__title__in=[ConstBookingStatus.CONFIRMED, ConstBookingStatus.INPROGRESS],
            check_in__lt=check_in,
            check_out__gt=check_out,
            hotel_room__id=obj.hotel_room_id
        ).exclude(id=obj_id)

        if busy_bookings.exists():
            raise BookingExistsException("This room is already booked for there dates")

        services = validation_data.pop('services', [])
        new_price = self.calculate(hotel_room_id=obj.hotel_room_id, obj_id=obj_id, services=services)
        validation_data["price"] = new_price
        result = super().update(obj_id, **validation_data)

        self._booking_to_service_rep.delete_by_booking_id(obj_id=obj_id)
        additional_data = {
            'check_in': check_in,
            'check_out': check_out,
            'number_of_guests': validation_data.get('number_of_guests')
        }
        for service in services:
            price = CalculatorManager.calculate(service=service, booking=result, **additional_data)
            self._booking_to_service_rep.create(
                booking=result,
                service=service,
                price = price
            )

        transaction.on_commit(
            lambda: self.notify_observers(result, ConstBookingEvent.UPDATED)
        )

        return result

    def calculate(self, 
        services: list, 
        hotel_room_id: HotelRoom,
        obj_id: int | None=None,
        dates: list | None=None, 
        number_of_guests: int | None=None
    ) -> float:
        obj = self._rep.get_by_id(obj_id=obj_id) if obj_id else None

        if dates:
            check_in, check_out = dates
        elif obj:
            check_in, check_out = (obj.check_in, obj.check_out)
        else:
            return 0.0

        if not number_of_guests:
            if obj:
                number_of_guests = obj.number_of_guests
            else:
                return 0

        days = (check_out - check_in).days
        hotel_room = self._hotel_room_rep.get_by_id(hotel_room_id)

        price = Decimal('0.00')
        price += hotel_room.price * days

        additional_date = {
            'check_in': check_in,
            'check_out': check_out,
            'number_of_guests': number_of_guests
        }

        for service in services:
            service_price = CalculatorManager.calculate(
                service=service,
                booking=obj,
                **additional_date,
            )
            price += service_price

        return price

    @transaction.atomic
    def stay_start(self, obj_id: int):
        # State
        booking = self._rep.get_by_id(obj_id=obj_id)
        state = BookingStateFactory.create(booking)
        state.start(booking)
        booking.check_out = max(booking.check_out, date.today())
        self._rep.update(booking)

        # Room
        room = booking.hotel_room
        room.status = self._hotel_room_status_rep.get_by_title(ConstRoomStatus.OCCUPIED)
        self._hotel_room_rep.update(room)

    @transaction.atomic
    def complete_booking(self, obj_id: int):
        # State
        booking = self._rep.get_by_id(obj_id=obj_id)
        state = BookingStateFactory.create(booking)
        state.complete(booking)
        booking.check_out = min(booking.check_out, date.today())
        self._rep.update(booking)

        # Room
        room = booking.hotel_room
        room.status = self._hotel_room_status_rep.get_by_title(ConstRoomStatus.VACANT)
        self._hotel_room_rep.update(room)

        # Bonus
        user = booking.user
        if user:
            days = (booking.check_out - booking.check_in).days
            user.bonuses += ConstBonuses.DAY * days
            for service in booking.services.all():
                user.bonuses += service.bonus if service.bonus else 1
            self._user_rep.update(user)

        transaction.on_commit(
            lambda: self.notify_observers(booking, ConstBookingEvent.COMPLETED)
        )

    @transaction.atomic
    def cancel_booking(self, obj_id: int):
        booking = self._rep.get_by_id(obj_id=obj_id)
        
        state = BookingStateFactory.create(booking)
        state.cancel(booking)
        self._rep.update(booking)

        transaction.on_commit(
            lambda: self.notify_observers(booking, ConstBookingEvent.CANCELLED)
        )

    def notify_observers(self, booking: Booking, event: ConstBookingEvent):
        for observer in self._observers:
            observer.update(booking, event)
