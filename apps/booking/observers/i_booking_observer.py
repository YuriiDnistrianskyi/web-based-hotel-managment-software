from abc import ABC, abstractmethod

from apps.booking.constants import ConstBookingEvent
from apps.booking.models import Booking


class IBookingObserver(ABC):
    @abstractmethod
    def update(self, booking: Booking, event: ConstBookingEvent):
        pass
