from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import String, ForeignKey, DateTime, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.models.associations import movie_genre_association
from src.database.models.base import Base

if TYPE_CHECKING:
    from src.database.models.genre import Genre
    from src.database.models.rating import Rating


class Movie(Base):
    """Фильм"""

    __tablename__ = "movie"

    title: Mapped[str] = mapped_column(
        String(150),
    )
    description: Mapped[str | None] = mapped_column(String(450), nullable=True)
    release_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    average_rating: Mapped[float] = mapped_column(Float, default=0.0)
    total_ratings: Mapped[int] = mapped_column(Integer, default=0)
    rating_sum: Mapped[float] = mapped_column(Float, default=0.0)
    genre_id: Mapped[int | None] = mapped_column(ForeignKey("genre.id"), nullable=True)

    genres: Mapped[list["Genre"]] = relationship(
        secondary=movie_genre_association,
        back_populates="movies",
        lazy="select",
    )
    ratings: Mapped[list["Rating"]] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )
