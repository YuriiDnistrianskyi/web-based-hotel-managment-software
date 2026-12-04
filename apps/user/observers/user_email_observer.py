import logging

from apps.user.constants import ConstUserEvent, ConstUserRole
from apps.user.models import User
from core.services import EmailTemplateService, email_service

from .i_user_observer import IUserObserver

logger = logging.getLogger(__name__)


class UserEmailObserver(IUserObserver):
    def update(self, user: User, event: ConstUserEvent):
        try:
            if user.get_role != ConstUserRole.USER:
                return

            subject = None
            if event == ConstUserEvent.REGISTERED:
                subject = 'Success registration'
                message = EmailTemplateService.get_msg_for_register(user)
            else:
                return

            email_service.send(
                subject=subject,
                message=message,
                email=user.email
            )
        except Exception as ex:
            logger.exception(f'Error: {ex}')
