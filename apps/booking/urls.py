from django.urls import path

from apps.booking.views.booking_cancel_view import cancel_booking
from apps.booking.views.booking_complete_view import complete_booking
from apps.booking.views.booking_create_view import BookingCreateView
from apps.booking.views.booking_price_view import booking_price
from apps.booking.views.booking_start_view import stay_start
from apps.booking.views.booking_update_view import BookingUpdateView
from apps.booking.views.bookings_view import BookingsView
from apps.booking.views.history_view import HistoryView

urlpatterns = [
    path('dashboard/bookings/', BookingsView.as_view(), name='admin_bookings'),
    path('bookings/', HistoryView.as_view(), name='history'),
    path('bookings/create/room/<int:hotel_room_id>', BookingCreateView.as_view(), name='booking_create'),
    path('bookings/<int:pk>/edit', BookingUpdateView.as_view(), name='booking_edit'),
    path('bookings/<int:booking_id>/cancel/', cancel_booking, name='booking_cancel'),
    path('bookings/<int:booking_id>/start/', stay_start, name='booking_start'),
    path('bookings/<int:booking_id>/complete/', complete_booking, name='booking_complete'),
    path('bookings/price/<int:hotel_room_id>/', booking_price, name='booking_price'),
    path('dashboard/bookings/', BookingsView.as_view(), name='admin_bookings')
]
