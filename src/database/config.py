from litestar.plugins.sqlalchemy import (
    SQLAlchemyInitPlugin,
    AsyncSessionConfig,
    SQLAlchemyAsyncConfig,
)

from src.core.config.settings import settings

session_config = AsyncSessionConfig(expire_on_commit=False)
sqlalchemy_config = SQLAlchemyAsyncConfig(
    connection_string=settings.POSTGRES_CONNECTION_URL,
    session_config=session_config,
)
sqlalchemy_plugin = SQLAlchemyInitPlugin(
    config=sqlalchemy_config,
)
