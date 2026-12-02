from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied


class RoleRequiredMixin(LoginRequiredMixin):
    allowed_roles = []

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated and request.user.get_role() not in self.allowed_roles:
            raise PermissionDenied

        return super().dispatch(request, *args, **kwargs)
