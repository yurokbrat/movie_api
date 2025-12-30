from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.models.base import Base

if TYPE_CHECKING:
    from src.database.models.movie import Movie


class Genre(Base):
    """Жанр"""

    __tablename__ = "genre"

    name: Mapped[str] = mapped_column(
        String(50),
        unique=True,
    )
    description: Mapped[str | None] = mapped_column(String(200), nullable=True)
    movies: Mapped[list["Movie"]] = relationship(
        secondary="movie_genre", back_populates="genres", lazy="select"
    )
