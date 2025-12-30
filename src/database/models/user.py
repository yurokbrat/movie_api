from typing import TYPE_CHECKING

from litestar_users.adapter.sqlalchemy.mixins import SQLAlchemyUserMixin
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.database.models.base import Base

if TYPE_CHECKING:
    from src.database.models.rating import Rating


class User(Base, SQLAlchemyUserMixin):
    """Модель пользователя."""

    __tablename__ = "user"
    first_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    last_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    age: Mapped[int | None] = mapped_column(Integer, nullable=True)

    ratings: Mapped[list["Rating"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
