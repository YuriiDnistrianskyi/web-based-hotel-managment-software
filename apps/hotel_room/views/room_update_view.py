from django import forms
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import UpdateView

from apps.hotel_room.forms import RoomUpdateForm
from apps.hotel_room.models import HotelRoom
from apps.hotel_room.services import hotel_room_service
from apps.user.mixins import AdminRequiredMixin


class RoomUpdateView(AdminRequiredMixin, UpdateView):
    model = HotelRoom
    form_class = RoomUpdateForm
    template_name = 'hotel_room/edit.html'
    context_object_name = 'room'

    def form_valid(self, form):
        try:
            hotel_room_service.update(
                obj_id=self.object.id,
                number=form.cleaned_data['number'],
                discription=form.cleaned_data['discription'],
                image=form.cleaned_data['image'],
                capacity=form.cleaned_data['capacity'],
                price=form.cleaned_data['price'],
                type=form.cleaned_data['type']
            )
            return redirect(reverse_lazy('admin_rooms'))
        except forms.ValidationError as error:
            form.add_error(None, error)
            return self.form_invalid(form)
