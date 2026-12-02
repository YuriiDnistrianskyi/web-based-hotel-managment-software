from datetime import date, timedelta

from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.urls import reverse_lazy
from django.views.generic import FormView

from apps.booking.exceptions.booking_exists_exception import BookingExistsException
from apps.booking.forms.booking_create_form import BookingCreateForm
from apps.booking.services import booking_service
from apps.hotel_room.services import hotel_room_service
from apps.user.constants import ConstUserRole
from apps.user.services import user_service


class BookingCreateView(LoginRequiredMixin, FormView):
    form_class = BookingCreateForm
    template_name = 'booking/create.html'
    success_url = reverse_lazy('home')

    def dispatch(self, request, *args, **kwargs):
        self.hotel_room = hotel_room_service.get_by_id(
            obj_id=kwargs['hotel_room_id']
        )

        if not self.hotel_room:
            raise Http404

        return super().dispatch(request, *args, **kwargs)

    def get_initial(self):
        initial = super().get_initial()

        today = date.today()
        tomorrow = today + timedelta(days=1)

        initial.update({
            'check_in': self.request.GET.get('check_in', today),
            'check_out': self.request.GET.get('check_out', tomorrow),
            'number_of_guests': self.request.GET.get('capacity') or self.hotel_room.capacity
        })

        return initial

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['hotel_room'] = self.hotel_room
        return kwargs

    def form_valid(self, form):
        try:
            data = form.cleaned_data

            is_admin = self.request.user.get_role() == ConstUserRole.ADMIN
            user_id = self.request.POST.get('client_id') if is_admin else self.request.user.id
            if not user_id:
                raise forms.ValidationError("No client selected, or the client does not exist")

            booking_service.create(
                user_id=user_id,
                check_in=data.get('check_in'),
                check_out=data.get('check_out'),
                number_of_guests=data.get('number_of_guests'),
                services=data.get('services', []),
                hotel_room=self.hotel_room,
            )

            return super().form_valid(form)
        except forms.ValidationError as error:
            form.add_error(None, error)
            return self.form_invalid(form)
        except BookingExistsException as error:
            form.add_error(None, error)
            return self.form_invalid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        is_admin = self.request.user.get_role() == ConstUserRole.ADMIN

        client_email = self.request.GET.get("client_email", "").strip()
        selected_client = user_service.get_by_email(email=client_email)

        context.update({
            'hotel_room': self.hotel_room,
            'is_admin': is_admin,
            'layout_template': 'admin.html' if is_admin else 'base.html',
            'clients': user_service.get(
                role__title=ConstUserRole.USER,
                is_active=True
                ) 
                if is_admin else None,
            'selected_client': selected_client
        })

        return context
