from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from apps.booking.services import booking_service
from apps.user.constants import ConstUserRole
from apps.user.role_required import role_required


@login_required
@role_required(ConstUserRole.ADMIN)
@require_POST
def complete_booking(request, booking_id):
    booking_service.complete_booking(booking_id)
    return redirect(request.META.get("HTTP_REFERER", "admin_bookings"))
