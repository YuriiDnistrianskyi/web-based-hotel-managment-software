import logging

from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from apps.user.constants import ConstUserRole
from apps.user.role_required import role_required
from apps.user.services import auth_service, user_service

logger = logging.getLogger(__name__)

@login_required
@role_required(ConstUserRole.USER)
@require_POST
def user_delete_view(request):
    user_id = request.user.id
    with transaction.atomic():
        user_service.delete(user_id)
    auth_service.logout(request)
    return redirect('login')
