from datetime import date

from django.views.generic import ListView

from apps.booking.constants import ConstBookingStatus
from apps.booking.services import booking_service, service_service
from apps.hotel_room.views.home_view import parse_date
from apps.user.mixins import AdminRequiredMixin


class BookingsView(AdminRequiredMixin, ListView):
    template_name = 'booking/bookings.html'
    context_object_name = 'bookings'
    paginate_by = 36

    def get_filters(self):
        filters = {}

        check_in = parse_date(self.request.GET.get('check_in', ''))
        check_out = parse_date(self.request.GET.get('check_out', ''))
        user_email = self.request.GET.get('email', '').split()
        status = self.request.GET.get('status', '')
        services = [int(s) for s in self.request.GET.getlist('services') if s.isdigit()]

        if check_in:
            filters['check_in__gte'] = check_in
        if check_out:
            filters['check_out__lte'] = check_out
        if user_email:
            filters['user__email__icontains'] = user_email[0]
        if status:
            filters['status__title'] = status
        if services:
            filters['cf_services'] = services

        return filters

    def get_queryset(self):
        filters = self.get_filters()
        return (booking_service.get(**filters)
                .select_related('user', 'hotel_room__type', 'status')
                .prefetch_related('services')
                .distinct()
                .order_by('status__id', 'check_in')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context.update({
            'statuses': ConstBookingStatus.TYPES,
            'services': service_service.get(),
            'selected_check_in': self.request.GET.get('check_in', ''),
            'selected_check_out': self.request.GET.get('check_out', ''),
            'selected_email': self.request.GET.get('email', '').strip(),
            'selected_status': self.request.GET.get('status', ''),
            'selected_services': self.request.GET.getlist('services', []),
            'today': date.today()
        })
        return context
