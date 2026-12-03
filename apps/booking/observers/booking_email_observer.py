import logging

from apps.booking.constants import ConstBookingEvent
from apps.booking.models import Booking
from apps.booking.services import email_service
from apps.booking.services.email_template_service import EmailTemplateService

from .i_booking_observer import IBookingObserver

logger = logging.getLogger(__name__)


class BookingEmailObserver(IBookingObserver):
    def update(self, booking: Booking, event: ConstBookingEvent):
        try:
            subject = None
            if event == ConstBookingEvent.CREATED:
                subject = 'Booking confirmation'
                message = EmailTemplateService.get_msg_create_booking(booking)
            elif event == ConstBookingEvent.UPDATED:
                subject = 'Booking updated'
                message = EmailTemplateService.get_msg_update_booking(booking)
            elif event == ConstBookingEvent.COMPLETED:
                subject = 'Booking completed'
                message = EmailTemplateService.get_msg_complete_booking(booking)
            elif event == ConstBookingEvent.CANCELLED:
                subject = 'Booking canceled'
                message = EmailTemplateService.get_msg_cancel_booking(booking)
            else:
                return

            email_service.send(
                subject=subject,
                message=message,
                email=booking.customer_email
            )
        except Exception as ex:
            logger.exception(f'Error: {ex}')
