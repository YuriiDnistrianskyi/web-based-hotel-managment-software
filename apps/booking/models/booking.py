from django.core.validators import MinValueValidator
from django.db import models

from apps.booking.models.booking_status_type import BookingStatusType
from apps.hotel_room.models.hotel_room import HotelRoom
from apps.user.models.user import User

from .service import Service


class Booking(models.Model):
    """
        id int [primary key, increment]
        roomId int [not null, ref: > HotelRoom.id]
        userId int [not null, ref: > User.id]
        checkInDate date [not null]
        checkOutDate date [not null]
        meals bool [not null]
        transfer bool [not null]
        spa bool [not null]
        price int [not null]
        statusId int [not null, ref: > BookingStatusType.id]
    """

    hotel_room = models.ForeignKey(
        HotelRoom,
        on_delete=models.CASCADE,
        related_name="bookings"
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bookings",
        null=True,
        blank=True
    )
    customer_email = models.EmailField(null=True)
    customer_name = models.CharField(max_length=100, null=True)

    check_in = models.DateField()
    check_out = models.DateField()
    number_of_guests = models.IntegerField(validators=[MinValueValidator(1)])
    price = models.IntegerField()

    status = models.ForeignKey(
        BookingStatusType, 
        on_delete=models.CASCADE,
        related_name="bookings"
    )

    services = models.ManyToManyField(
        Service,
        through="BookingToService",
        related_name="bookings"
    )

    @staticmethod
    def factory(**validation_data):
        return Booking.objects.create(
            **validation_data
        )
