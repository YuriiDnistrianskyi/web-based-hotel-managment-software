from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from apps.user.constants import ConstUserRole
from apps.user.role_required import role_required
from apps.user.services import user_service


@login_required
@role_required(ConstUserRole.ADMIN)
@require_POST
def admin_user_delete_view(request, user_id):
    user_service.delete(user_id)
    return redirect('admin_users')
