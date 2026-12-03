
from datetime import date, timedelta

from apps.booking.exceptions import BookingExistsException
from apps.booking.services import booking_service
from apps.hotel_room.models import HotelRoom
from apps.user.models import User

TEST_BOOKINGS = [
    {
        "user_email": "test@test1.com",
        "room_number": "101",
        "days_from_today": 10,
        "duration": 3,
        "number_of_guests": 1,
    },
    {
        "user_email": "test@test2.com",
        "room_number": "102",
        "days_from_today": 15,
        "duration": 5,
        "number_of_guests": 2,
    },
    {
        "user_email": "test@test3.com",
        "room_number": "103",
        "days_from_today": 20,
        "duration": 2,
        "number_of_guests": 2,
    },
    {
        "user_email": "test@test4.com",
        "room_number": "201",
        "days_from_today": 25,
        "duration": 4,
        "number_of_guests": 2,
    },
    {
        "user_email": "test@test5.com",
        "room_number": "202",
        "days_from_today": 30,
        "duration": 3,
        "number_of_guests": 3,
    },
]


def create_test_bookings():
    """Create sample bookings and return created/skipped counts."""
    created_count = 0
    skipped_count = 0

    today = date.today()

    for booking_data in TEST_BOOKINGS:
        try:
            user = User.objects.get(
                email=booking_data["user_email"],
                is_active=True
            )

            room = HotelRoom.objects.get(
                number=booking_data["room_number"]
            )

            check_in = today + timedelta(
                days=booking_data["days_from_today"]
            )

            check_out = check_in + timedelta(
                days=booking_data["duration"]
            )

            booking_service.create(
                user_id=user.id,
                hotel_room=room,
                check_in=check_in,
                check_out=check_out,
                number_of_guests=booking_data["number_of_guests"],
                services=[],
            )

        except (User.DoesNotExist, HotelRoom.DoesNotExist):
            skipped_count += 1
            continue

        except BookingExistsException:
            skipped_count += 1
            continue

        created_count += 1

    return {
        "created": created_count,
        "skipped": skipped_count
    }
