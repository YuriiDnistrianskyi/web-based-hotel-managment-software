from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from apps.booking.services import booking_service
from apps.user.constants import ConstUserRole


@login_required
@require_POST
def cancel_booking(request, booking_id):
    role = request.user.get_role()
    if role == ConstUserRole.USER and booking_service.get_by_id(booking_id).user != request.user:
        return redirect("hostory")

    booking_service.cancel_booking(booking_id)
    return redirect("admin_bookings" if role == ConstUserRole.ADMIN else "history")
