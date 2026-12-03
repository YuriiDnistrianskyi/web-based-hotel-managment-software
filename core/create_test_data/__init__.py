from .booking_data import create_test_bookings
from .hotel_room_data import create_test_rooms
from .user_data import create_test_users

create_funcs = {
    'users': create_test_users,
    'rooms': create_test_rooms,
    'bookings': create_test_bookings
}
