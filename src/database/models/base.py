from datetime import datetime
from typing import Any

from advanced_alchemy.repository import SQLAlchemyAsyncRepository
from litestar.plugins.sqlalchemy import UUIDBase
from sqlalchemy import Column, DateTime, func
from sqlalchemy.orm import mapped_column, Mapped


class Base(UUIDBase):
    """Base model"""

    __abstract__ = True

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
    )

    async def update_fields(
        self,
        *,
        repo: SQLAlchemyAsyncRepository | None = None,
        should_commit: bool = True,
        **kwargs: Any,
    ) -> None:
        """Обновить поля модели"""
        updated_fields = []
        for key, value in kwargs.items():
            if hasattr(self, key):
                field = getattr(self, key)
                if field != value:
                    updated_fields.append(key)
                    setattr(self, key, value)
        if should_commit and repo:
            await repo.session.commit()
            await repo.session.refresh(self)
