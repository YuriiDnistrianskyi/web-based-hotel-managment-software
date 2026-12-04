from django.db import transaction

from apps.user.constants import ConstUserEvent
from apps.user.hashed_facade import HashedFacade
from apps.user.models.user import User
from apps.user.observers import IUserObserver
from core.services.base_service import BaseService


class UserService(BaseService[User]):
    def __init__(
            self, 
            rep,
            observers: list[IUserObserver]
    ):
        super().__init__(rep)
        self._observers = observers

    def get_by_email(self, email: str) -> User:
        return self._rep.get_active_by_email(email)

    @transaction.atomic
    def create(self, **validation_data):
        email = validation_data.get('email')

        if self._rep.get(email=email, is_active=True).exists():
            raise ValueError(f"User already exists with email: {email}")

        if validation_data.get('phone') and self._rep.get(phone=validation_data['phone'], is_active=True).exists():
            raise ValueError(f"User already exists with phone: {validation_data['phone']}")

        if 'password' in validation_data:
            validation_data['password_hash'] = HashedFacade.hash(validation_data.pop('password'))
        result = super().create(**validation_data)

        transaction.on_commit(
            lambda: self.notify_observers(result, ConstUserEvent.REGISTERED)
        )
        return result

    def delete(self, obj_id):
        obj = self._rep.get_by_id(obj_id)
        obj.is_active = False
        self._rep.update(obj)

    def notify_observers(self, user: User, event: ConstUserEvent):
        for observer in self._observers:
            observer.update(user, event)
