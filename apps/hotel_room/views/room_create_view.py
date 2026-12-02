from django import forms
from django.urls import reverse_lazy
from django.views.generic import FormView

from apps.hotel_room.forms import RoomCreateForm
from apps.hotel_room.services import hotel_room_service
from apps.user.mixins import AdminRequiredMixin


class RoomCreateView(AdminRequiredMixin, FormView):
    form_class = RoomCreateForm
    template_name = 'hotel_room/create.html'
    success_url = reverse_lazy('admin_rooms')

    def form_valid(self, form):
        try:
            data = form.cleaned_data
            hotel_room_service.create(
                **data
            )
            return super().form_valid(form)
        except forms.ValidationError as error:
            form.add_error(None, error)
            return self.form_invalid(form)
