from litestar.connection import ASGIConnection
from litestar.exceptions import NotAuthorizedException
from litestar.handlers import BaseRouteHandler


def is_verified(connection: ASGIConnection, _: BaseRouteHandler) -> None:
    """Проверка, что пользователь верифицирован."""
    if not hasattr(connection, "user") or connection.user is None:
        raise NotAuthorizedException("Authentication required")

    if not connection.user.is_verified:
        raise NotAuthorizedException("User not verified")
