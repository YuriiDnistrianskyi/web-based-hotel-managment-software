from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import UpdateView

from apps.user.constants import ConstUserRole
from apps.user.forms.user_update_form import UserUpdateForm
from apps.user.models.user import User
from apps.user.services import user_service


class UserUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'user/edit.html'

    def get_object(self):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        is_admin = self.request.user.get_role() == ConstUserRole.ADMIN
        context.update({
            'is_admin': is_admin,
            'layout_template': 'admin.html' if is_admin else 'base.html',
        })
        return context

    def form_valid(self, form):
        try:
            user_service.update(
                obj_id=self.request.user.id,
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name']
            )
    
            return redirect(reverse_lazy('account'))
        except forms.ValidationError as error:
            form.add_error(None, error)
            return self.form_invalid(form)
