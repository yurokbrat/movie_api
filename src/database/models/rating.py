from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.models.base import Base

if TYPE_CHECKING:
    from src.database.models.movie import Movie
    from src.database.models.user import User


class Rating(Base):
    """Модель для хранения оценок пользователей."""

    __tablename__ = "rating"

    movie_id: Mapped[UUID] = mapped_column(ForeignKey("movie.id"))
    user_id: Mapped[UUID] = mapped_column(ForeignKey("user.id"))
    rating: Mapped[int] = mapped_column(Integer())

    movie: Mapped["Movie"] = relationship(back_populates="ratings")
    user: Mapped["User"] = relationship(back_populates="ratings")

    __table_args__ = (UniqueConstraint("movie_id", "user_id", name="uq_movie_user"),)
