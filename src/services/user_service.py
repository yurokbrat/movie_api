import logging
from typing import Any

from litestar.connection.request import Request
from litestar_users.service import BaseUserService

from src.database.models.user import User


class UserService(BaseUserService[User, Any, Any]):
    """Сервис для работы с пользователем."""

    async def post_registration_hook(
        self, user: User, request: Request | None = None
    ) -> None:
        """Хук после регистрации пользователя."""
        logging.info(f"User <{user.email}> has registered!")

    async def send_verification_token(self, user: User, token: str) -> None:
        """Отправить токен для верификации."""
        logging.info(f"Verification token for user {user.id} - {token}")
