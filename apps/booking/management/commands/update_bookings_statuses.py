from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.booking.constants import ConstBookingStatus
from apps.booking.services import booking_service


class Command(BaseCommand):
    help = 'Update bookings statuses'

    def handle(self, *args, **kwargs):
        today = timezone.localdate()

        bookings_for_cancel = booking_service.get(
            status__title=ConstBookingStatus.CONFIRMED,
            check_in__lt=today
        )
        total_for_cancel = bookings_for_cancel.count()
        for booking in bookings_for_cancel:
            booking_service.cancel_booking(booking.id)

        bookings_for_complete = booking_service.get(
            status__title=ConstBookingStatus.INPROGRESS,
            check_out__lt=today
        )
        total_for_complete = bookings_for_complete.count()
        for booking in bookings_for_complete:
            booking_service.complete_booking(booking.id)

        self.stdout.write(
            self.style.SUCCESS(f'{today}: Booking statuses update\n'
                               f'CANCELED: {total_for_cancel}\n'
                               f'COMPLETED: {total_for_complete}\n'
            )
        )
