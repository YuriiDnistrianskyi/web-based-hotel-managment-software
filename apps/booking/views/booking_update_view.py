from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import UpdateView

from apps.booking.forms.booking_update_form import BookingUpdateForm
from apps.booking.models.booking import Booking
from apps.booking.services import booking_service
from apps.user.constants import ConstUserRole


class BookingUpdateView(LoginRequiredMixin, UpdateView):
    model = Booking
    form_class = BookingUpdateForm
    template_name = 'booking/edit.html'

    def get_queryset(self):
        is_admin = self.request.user.get_role() == ConstUserRole.ADMIN
        return (
            booking_service.get() 
            if is_admin 
            else booking_service.get(user_id=self.request.user.id)
        )

    def form_valid(self, form):
        try:
            is_admin = self.request.user.get_role() == ConstUserRole.ADMIN

            booking_service.update(
                obj_id=self.object.id,
                check_in=form.cleaned_data['check_in'],
                check_out=form.cleaned_data['check_out'],
                number_of_guests=form.cleaned_data['number_of_guests'],
                services=form.cleaned_data['services']
            )

            return redirect(reverse_lazy('admin_bookings' if is_admin else 'history'))
        except forms.ValidationError as error:
            form.add_error(None, error)
            return self.form_invalid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        is_admin = self.request.user.get_role() == ConstUserRole.ADMIN

        context.update({
            'is_admin': is_admin,
            'layout_template': 'admin.html' if is_admin else 'base.html'
        })

        return context
