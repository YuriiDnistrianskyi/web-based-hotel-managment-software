from django.db.models import Count
from django.views.generic import ListView

from apps.user.constants import ConstUserRole
from apps.user.mixins import AdminRequiredMixin
from apps.user.services import user_service


class UsersView(AdminRequiredMixin, ListView):
    template_name = 'user/users.html'
    context_object_name = 'users'
    paginate_by = 10

    def get_queryset(self):
        data = {
            'role__title': ConstUserRole.USER,
            'is_active': True
        }

        user_email = self.request.GET.get('email')
        if user_email:
            data['email__icontains'] = user_email

        users = user_service.get(
            **data
        )

        sort_by = self.request.GET.get('sort')
        if sort_by == 'bookings':
            users = users.annotate(bookings_count=Count('bookings')).order_by('-bookings_count')
        elif sort_by == 'bonuses':
            users = users.order_by('-bonuses')

        return users
