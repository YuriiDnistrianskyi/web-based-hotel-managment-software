from apps.booking.constants.const_booking_status import ConstBookingStatus
from apps.booking.models.booking import Booking
from apps.booking.repositories import booking_status_rep

from .base_state import BaseState


class InProgressState(BaseState):
    def complet(self, booking):
        booking.status = booking_status_rep.get_by_title(
            title=ConstBookingStatus.COMPLETED
        )
        booking.save()
    
    def cancel(booking: Booking):
        booking.status = booking_status_rep.get_ty_title(
            title=ConstBookingStatus.CANCELLED
        )
        booking.save()
