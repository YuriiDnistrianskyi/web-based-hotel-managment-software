from apps.booking.constants.const_booking_status import ConstBookingStatus
from apps.booking.models.booking import Booking
from apps.booking.repositories import booking_status_rep

from .base_state import BaseState


class InProgressState(BaseState):
    def complete(self, booking):
        booking.status = booking_status_rep.get_by_title(
            title=ConstBookingStatus.COMPLETED
        )
    
    def cancel(self, booking: Booking):
        booking.status = booking_status_rep.get_by_title(
            title=ConstBookingStatus.CANCELLED
        )
