from datetime import datetime
from uuid import UUID

from src.schemas.base import BaseSchema
from src.schemas.genre import ReadGenreSchema


class BaseMovieSchema(BaseSchema):
    """Базовые поля фильма для всех схем"""

    title: str
    description: str | None = None
    release_date: datetime


class CreateMovieSchema(BaseMovieSchema):
    """Схема для создания фильма"""

    genres: list[UUID] = []


class UpdateMovieSchema(BaseMovieSchema):
    """Схема для обновления фильма"""

    title: str | None = None  # type: ignore[assignment]
    release_date: datetime | None = None  # type: ignore[assignment]
    genres: list[UUID] | None = None


class MovieListItemSchema(BaseSchema):
    """Схема для элемента списка"""

    id: UUID
    title: str
    release_date: datetime
    average_rating: float


class MovieDetailSchema(MovieListItemSchema):
    """Схема для детального просмотра"""

    total_ratings: int
    description: str | None
    created_at: datetime
    updated_at: datetime
    genres: list[ReadGenreSchema] = []
