from apps.user.observers import user_email_observer
from apps.user.repositories import user_rep

from .auth_service import AuthService
from .user_service import UserService

user_service = UserService(
    rep=user_rep,
    observers=[
        user_email_observer
    ]
)
auth_service = AuthService(user_service)
