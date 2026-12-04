from apps.booking.models import Booking
from apps.user.models import User


class EmailTemplateService:
    @staticmethod
    def get_msg_create_booking(
        booking: Booking
    ) -> str:
        return (
            f'Hello, {booking.customer_name}!\n\n'
            'Your booking has been successfully confirmed.\n\n'
            f'Check-in: {booking.check_in}\n'
            f'Check-out: {booking.check_out}\n\n'
            'Thank you for choosing our hotel!'
        )

    def get_msg_update_booking(
        booking: Booking
    ) -> str:
        return (
            f'Hello, {booking.customer_name}!\n\n'
            'Your booking has been successfully updated.\n\n'
            f'Check-in: {booking.check_in}\n'
            f'Check-out: {booking.check_out}\n\n'
            'Thank you for choosing our hotel!'
        )

    @staticmethod
    def get_msg_complete_booking(
        booking: Booking
    ) -> str:
        return (
            f'Hello, {booking.customer_name}!\n\n'
            'Your stay has been successfully completed. '
            'Thank you for choosing our hotel!\n\n'
            f'Check-in: {booking.check_in}\n'
            f'Check-out: {booking.check_out}\n\n'
            'We hope to see you again!'
        )

    @staticmethod
    def get_msg_cancel_booking(
        booking: Booking
    ) -> str:
        return (
            f'Hello, {booking.customer_name}!\n\n'
            'Your booking has been cancelled.\n\n'
            f'Check-in: {booking.check_in}\n'
            f'Check-out: {booking.check_out}\n\n'
            'If you have any questions, please contact our hotel.'
        )

    @staticmethod
    def get_msg_for_register(
        user: User
    ) -> str:
        return (
            f'Hello, {user.first_name}!\n\n'
            'Your account has been successfully created.\n'
            'Welcome to our hotel!\n\n'
            'Thank you for choosing us.'
        )
    