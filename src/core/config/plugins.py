from litestar.security.jwt import JWTCookieAuth
from litestar_users import LitestarUsersPlugin, LitestarUsersConfig
from litestar_users.config import (
    AuthHandlerConfig,
    RegisterHandlerConfig,
    VerificationHandlerConfig,
    CurrentUserHandlerConfig,
)

from src.core.config.settings import settings
from src.database.models.user import User
from src.schemas.user import UserReadDTO, UserRegistrationDTO, UserUpdateDTO
from src.services import UserService

litestar_user_plugin = LitestarUsersPlugin(
    config=LitestarUsersConfig(
        auth_backend_class=JWTCookieAuth,
        secret=settings.JWT_SECRET,
        user_model=User,
        user_read_dto=UserReadDTO,
        user_registration_dto=UserRegistrationDTO,
        user_update_dto=UserUpdateDTO,
        user_service_class=UserService,
        auth_handler_config=AuthHandlerConfig(),
        register_handler_config=RegisterHandlerConfig(),
        verification_handler_config=VerificationHandlerConfig(),
        auto_commit_transactions=True,
        current_user_handler_config=CurrentUserHandlerConfig(tags=["Пользователи"]),
    )
)
