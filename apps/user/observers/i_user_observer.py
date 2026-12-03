from abc import ABC, abstractmethod

from apps.booking.constants import ConstBookingEvent
from apps.booking.models import Booking


class IUserObserver(ABC):
    @abstractmethod
    def update(self, booking: Booking, event: ConstBookingEvent):
        pass
